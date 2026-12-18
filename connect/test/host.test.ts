// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The Connect runtime host and the message log on Tubebe: every message and attempt recorded, dead letters by a final
// attempt (Tubebe raises the exception, never the runner twice), replays requested on Tubebe run again, and passes
// scheduled per connection with backoff.

import assert from "node:assert/strict";
import { test } from "node:test";

import { ApiMessageLog, ConnectHost, ConnectorStopped, MemoryStore, Runner, TransientProblem, TubebeGateway, problem, type Adapter, type ApplyOutcome, type Capabilities, type Schemas, type TubebeEvent } from "../src/index.ts";

const CON = "con_01M6XE64S4HX14BKXDWQ3JH8RS";

class Gateway extends TubebeGateway {
  events: TubebeEvent[] = [];
  messages = new Map<string, Schemas["IntegrationMessage"]>();
  attempts: { id: string; body: Schemas["IntegrationMessageAttemptCreate"] }[] = [];
  exceptions: Schemas["IntegrationExceptionReport"][] = [];
  contained = false;
  constructor() {
    super({ connectionId: CON, environment: "sandbox", accessToken: "test" } as unknown as ConstructorParameters<typeof TubebeGateway>[0]);
  }
  override async gate(): Promise<Schemas["Connection"]> {
    if (this.contained) throw new ConnectorStopped("connection_contained", "contained");
    return { id: CON, status: "active" } as Schemas["Connection"];
  }
  override async eventsPage(cursor: string | undefined) {
    const start = cursor ? Number(cursor) : 0;
    return { data: this.events.slice(start), next_cursor: String(this.events.length), has_more: false };
  }
  override async getEvent(id: string) {
    return this.events.find((e) => e.id === id)!;
  }
  override async reportSync(): Promise<void> {}
  override async reportException(body: Schemas["IntegrationExceptionReport"]): Promise<Schemas["IntegrationException"]> {
    this.exceptions.push(body);
    return { id: "ixc_x" } as Schemas["IntegrationException"];
  }
  override async recordMessage(body: Schemas["IntegrationMessageCreate"]): Promise<Schemas["IntegrationMessage"]> {
    const prev = this.messages.get(body.external_id);
    const m = { ...(prev ?? { id: `imsg_${String(this.messages.size).padStart(26, "0")}` }), ...body } as Schemas["IntegrationMessage"];
    this.messages.set(body.external_id, m);
    return m;
  }
  override async recordAttempt(id: string, body: Schemas["IntegrationMessageAttemptCreate"]): Promise<Schemas["IntegrationMessage"]> {
    this.attempts.push({ id, body });
    return [...this.messages.values()].find((m) => m.id === id)!;
  }
  replayIds: string[] = [];
  override async messagesInState(): Promise<Schemas["IntegrationMessage"][]> {
    return this.replayIds.map((id) => ({ external_id: id, direction: "outbound", state: "replay_requested" }) as Schemas["IntegrationMessage"]);
  }
}

function event(n: number): TubebeEvent {
  return { id: `evt_${String(n).padStart(26, "0")}`, type: "order.created", tubebecorrelationid: `corr-${n}`,
    tubebetradeid: `trd_${String(n).padStart(26, "0")}`, data: { object: { id: `ord_${n}`, number: `PO-${n}` } } } as unknown as TubebeEvent;
}

class Scripted implements Adapter {
  readonly system = "test-erp";
  readonly store = "site";
  script = new Map<string, () => ApplyOutcome>();
  applied: string[] = [];
  async connect() {
    return { system: this.system, account: this.store, display: this.store };
  }
  capabilities(): Capabilities {
    return {} as Capabilities;
  }
  async health() {
    return { ok: true, detail: "" };
  }
  handles() {
    return true;
  }
  async applyEvent(e: TubebeEvent): Promise<ApplyOutcome> {
    const f = this.script.get(e.id);
    if (f) return f();
    this.applied.push(e.id);
    return { state: "applied" };
  }
  describeEvent(e: TubebeEvent) {
    const o = (e.data as unknown as { object: { number: string } }).object;
    return { document_type: "order" as const, document_number: o.number, related: [] };
  }
  pullKinds() {
    return [];
  }
  async pull() {
    return [];
  }
  async applyRecord(): Promise<ApplyOutcome> {
    return { state: "skipped" };
  }
  documentTypeOf() {
    return "other" as const;
  }
}

test("the message log records every message and attempt on Tubebe, with the event's correlation and trade", async () => {
  const gw = new Gateway();
  gw.events = [event(1), event(2)];
  const adapter = new Scripted();
  adapter.script.set(event(2).id, () => {
    throw problem("unsupported_field", "no field for the note", { field: "lines[0].note" });
  });
  const runner = new Runner(adapter, gw, new MemoryStore(), new ApiMessageLog(gw, { backend: "test-erp:orders", adapter: "test-erp@0.1.0" }));
  await runner.run();
  const m1 = gw.messages.get(event(1).id)!;
  assert.equal(m1.state, "delivered");
  assert.equal(m1.correlation_id, "corr-1");
  assert.equal(m1.trade_id, `trd_${"1".padStart(26, "0")}`);
  assert.equal(m1.document_number, "PO-1");
  assert.equal(gw.messages.get(event(2).id)!.state, "failed");
  assert.equal(gw.attempts.length, 2);
  assert.equal(gw.attempts[0]!.body.outcome, "succeeded");
  assert.equal(gw.attempts[1]!.body.outcome, "failed");
  assert.equal(gw.attempts[1]!.body.problem?.code, "unsupported_field");
  assert.equal(gw.attempts[1]!.body.backend, "test-erp:orders");
  assert.equal(gw.exceptions.length, 1); // the permanent problem, reported by the runner as before
});

test("a dead letter is a final attempt: Tubebe raises connector_unavailable, the runner does not report it twice", async () => {
  const gw = new Gateway();
  gw.events = [event(1)];
  const adapter = new Scripted();
  adapter.script.set(event(1).id, () => {
    throw new TransientProblem("ERP down", { source: "source_system", sourceCode: "503" });
  });
  const runner = new Runner(adapter, gw, new MemoryStore(), new ApiMessageLog(gw, { backend: "erp" }));
  await runner.run({ maxAttempts: 2 });
  await runner.run({ maxAttempts: 2 });
  const last = gw.attempts.at(-1)!.body;
  assert.equal(last.final, true);
  assert.equal(last.problem?.source, "source_system");
  assert.equal(gw.attempts[0]!.body.outcome, "retrying");
  assert.equal(gw.exceptions.length, 0);
});

test("a replay requested on Tubebe runs the failed event again", async () => {
  const gw = new Gateway();
  gw.events = [event(1)];
  const adapter = new Scripted();
  adapter.script.set(event(1).id, () => {
    throw problem("other", "no customer");
  });
  const store = new MemoryStore();
  const runner = new Runner(adapter, gw, store, new ApiMessageLog(gw, { backend: "erp" }));
  await runner.run();
  adapter.script.delete(event(1).id);
  gw.replayIds = [event(1).id];
  await runner.run();
  assert.deepEqual(adapter.applied, [event(1).id]);
  assert.equal(gw.messages.get(event(1).id)!.state, "delivered");
});

test("the host runs each connection on its own schedule, backs off after failures, and stops a contained one", async () => {
  const gw = new Gateway();
  gw.events = [event(1)];
  const adapter = new Scripted();
  let fail = true;
  adapter.script.set(event(1).id, () => {
    if (fail) throw new TransientProblem("busy", { source: "source_system" });
    return { state: "applied" };
  });
  const passes: number[] = [];
  const host = new ConnectHost({ onPass: (r) => passes.push(r.nextInMs) });
  host.add({ runner: new Runner(adapter, gw, new MemoryStore()), intervalMs: 1000, options: { maxAttempts: 10 } });
  const first = await host.passOnce(CON);
  assert.ok(first.nextInMs >= 1000 && first.nextInMs <= 2000, `backoff after a retry: ${first.nextInMs}`);
  fail = false;
  const second = await host.passOnce(CON);
  assert.equal(second.nextInMs, 1000);
  gw.contained = true;
  const third = await host.passOnce(CON);
  assert.match(third.report?.stopped ?? "", /contained/);
  host.wake(CON); // a stopped connection is not woken
  host.stop();
  assert.ok(passes.length >= 3);
});
