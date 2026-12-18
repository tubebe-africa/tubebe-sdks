// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The runner, idempotency, the stock-of-record check, the capability manifest, webhooks and the scaffold.

import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";

import {
  ConnectorStopped,
  IntegrationProblem,
  MappingRuntime,
  MemoryStore,
  Runner,
  TransientProblem,
  TubebeGateway,
  idempotencyKey,
  operationId,
  passed,
  problem,
  runDir,
  stockAuthority,
  usableBalance,
  validateManifest,
  webhookReceiver,
  type Adapter,
  type ApplyOutcome,
  type Capabilities,
  type Location,
  type Schemas,
  type TubebeEvent,
} from "../src/index.ts";
import { main, scaffold } from "../src/cli.ts";

// The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform
// repository only; in the public SDK repository they are skipped.
const PLATFORM_ONLY = existsSync(join(import.meta.dirname, "..", "..", "..", "internal", "connectkit")) ? false : "needs the Tubebe platform repository's connector test data";

const CON = "con_01M6XE64S4HX14BKXDWQ3JH8RS";

/** A gateway that never leaves the process: the events log, the reports and the syncs it was given. */
class FakeGateway extends TubebeGateway {
  events: TubebeEvent[] = [];
  exceptions: Schemas["IntegrationExceptionReport"][] = [];
  syncs: { status: string; latencyMs: number | undefined }[] = [];
  kitOn = true;
  constructor() {
    super({ connectionId: CON, environment: "sandbox", accessToken: "test" } as unknown as ConstructorParameters<typeof TubebeGateway>[0]);
  }
  override async gate(): Promise<Schemas["Connection"]> {
    if (!this.kitOn) throw new ConnectorStopped("kit_disabled", "GET /connections answered 404");
    return { id: CON, status: "active" } as Schemas["Connection"];
  }
  override async eventsPage(cursor: string | undefined, limit = 100) {
    const start = cursor ? Number(cursor) : 0;
    const data = this.events.slice(start, start + limit);
    const next = start + data.length;
    return { data, next_cursor: String(next), has_more: next < this.events.length };
  }
  override async getEvent(id: string): Promise<TubebeEvent> {
    return this.events.find((e) => e.id === id)!;
  }
  override async reportSync(status: "succeeded" | "partial" | "failed", _at?: Date, latencyMs?: number): Promise<void> {
    this.syncs.push({ status, latencyMs });
  }
  override async reportException(body: Schemas["IntegrationExceptionReport"]): Promise<Schemas["IntegrationException"]> {
    this.exceptions.push(body);
    return { id: `ixc_${String(this.exceptions.length).padStart(26, "0")}` } as Schemas["IntegrationException"];
  }
}

function event(n: number, type = "order.created"): TubebeEvent {
  return { id: `evt_${String(n).padStart(26, "0")}`, type, data: { object: { id: `ord_${String(n).padStart(26, "0")}`, number: `PO-${n}` } } } as unknown as TubebeEvent;
}

/** An adapter whose outcome per event is scripted. */
class ScriptedAdapter implements Adapter {
  readonly system = "test-erp";
  readonly store = "site-1";
  applied: string[] = [];
  script = new Map<string, () => ApplyOutcome>();
  async connect() {
    return { system: this.system, account: this.store, display: this.store };
  }
  capabilities(): Capabilities {
    return {} as Capabilities;
  }
  async health() {
    return { ok: true, detail: "ok" };
  }
  handles(type: string) {
    return type.startsWith("order.");
  }
  async applyEvent(e: TubebeEvent): Promise<ApplyOutcome> {
    const f = this.script.get(e.id);
    if (f) return f();
    this.applied.push(e.id);
    return { state: "applied" };
  }
  describeEvent(e: TubebeEvent) {
    const o = (e.data as unknown as { object: { id: string; number: string } }).object;
    return { document_type: "order" as const, document_number: o.number, related: [o.id] };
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

test("the runner: each event once, permanent problems reported once, transient ones retried then dead-lettered", async () => {
  const gw = new FakeGateway();
  gw.events = [event(1), event(2), event(3, "invoice.issued"), event(4)];
  const adapter = new ScriptedAdapter();
  adapter.script.set(event(2).id, () => {
    throw problem("unsupported_field", "the ERP has no field for the note", { field: "lines[0].note" });
  });
  let attempts = 0;
  adapter.script.set(event(4).id, () => {
    attempts++;
    throw new TransientProblem("ERP busy", { source: "source_system", sourceCode: "503" });
  });
  const store = new MemoryStore();
  const runner = new Runner(adapter, gw, store);
  const first = await runner.run({ maxAttempts: 2 });
  assert.deepEqual(adapter.applied, [event(1).id]);
  assert.equal(first.outbound.failed, 1);
  assert.equal(first.outbound.retrying, 1);
  assert.equal(gw.exceptions.length, 1);
  assert.equal(gw.exceptions[0]!.code, "unsupported_field");
  assert.equal(gw.exceptions[0]!.document_number, "PO-2");
  // the second pass applies nothing twice, and the transient one reaches its last attempt
  const second = await runner.run({ maxAttempts: 2 });
  assert.deepEqual(adapter.applied, [event(1).id]);
  assert.equal(attempts, 2);
  assert.equal(second.outbound.failed, 1);
  assert.equal(gw.exceptions.length, 2);
  assert.equal(gw.exceptions[1]!.code, "connector_unavailable");
  assert.equal(gw.exceptions[1]!.source, "source_system");
  // every pass reports its sync, with its duration
  assert.equal(gw.syncs.length, 2);
  assert.ok(gw.syncs.every((s) => typeof s.latencyMs === "number" && s.latencyMs >= 0));
  assert.equal(gw.syncs[0]!.status, "partial");
});

test("the runner stops before anything while the kit is off", async () => {
  const gw = new FakeGateway();
  gw.kitOn = false;
  gw.events = [event(1)];
  const adapter = new ScriptedAdapter();
  const report = await new Runner(adapter, gw, new MemoryStore()).run();
  assert.match(report.stopped ?? "", /404/);
  assert.deepEqual(adapter.applied, []);
  assert.equal(gw.syncs.length, 0);
});

test("replay runs a failed event again by its ID", async () => {
  const gw = new FakeGateway();
  gw.events = [event(1)];
  const adapter = new ScriptedAdapter();
  adapter.script.set(event(1).id, () => {
    throw problem("other", "no ERP customer for the buyer");
  });
  const store = new MemoryStore();
  const runner = new Runner(adapter, gw, store);
  await runner.run();
  adapter.script.delete(event(1).id);
  assert.ok(await Runner.replay(store, event(1).id));
  await runner.run();
  assert.deepEqual(adapter.applied, [event(1).id]);
});

test("idempotency keys: readable, bounded, hashed when long", () => {
  assert.equal(idempotencyKey("odoo", "db1", "sale.order/42", "2026-11-08 10:00:00"), "odoo:db1:sale.order_42:2026-11-08_10:00:00");
  const long = idempotencyKey("odoo", "db1", "x".repeat(300), "1");
  assert.ok(long.length <= 255 && long.startsWith("odoo:h:"));
  assert.ok(operationId("odoo", "db1", "y".repeat(200), "1").length <= 128);
  assert.equal(idempotencyKey("a", "b", "c", "d"), idempotencyKey("a", "b", "c", "d"));
});

test("stock of record: only the named connection writes an external outlet's stock; stale balances are not stock", () => {
  const loc = (x: Partial<Location>) => ({ id: "loc_1", object: "location", ...x }) as Location;
  assert.equal(stockAuthority(loc({}), CON).authoritative, false);
  assert.equal(stockAuthority(loc({ stock_of_record: "tubebe", stock_of_record_status: "active" }), CON).authoritative, false);
  const ext = { stock_of_record: "external", stock_of_record_status: "active", stock_of_record_config: { connection_id: CON } } as unknown as Partial<Location>;
  assert.equal(stockAuthority(loc(ext), CON).authoritative, true);
  assert.equal(stockAuthority(loc({ ...ext, stock_of_record_status: "switching" }), CON).authoritative, false);
  assert.equal(stockAuthority(loc(ext), "con_01M6XE64S4HX14BKXDWQ3JH8RT").authoritative, false);
  assert.ok(usableBalance({ freshness: "synced" }) && usableBalance({ freshness: "live" }) && usableBalance({}));
  assert.ok(!usableBalance({ freshness: "stale" }) && !usableBalance({ freshness: "unknown" }));
});

test("the mapping runtime files a refusal as an integration exception naming the field", { skip: PLATFORM_ONLY }, () => {
  const root = join(import.meta.dirname, "..", "..", "..", "internal", "connectkit", "mapping", "testdata", "templates");
  const rt = MappingRuntime.fromDir(root);
  assert.deepEqual(rt.refs(), ["test/order-response/out@1.0.0"]);
  assert.throws(() => rt.get("test/order-response/out@latest"), /@latest/);
  assert.throws(() => rt.map("test/order-response/out@1.0.0", { order: { number: "PO-1", lines: [] }, colour: "red" }), (err) => {
    assert.ok(err instanceof IntegrationProblem);
    const p = err.problems.find((x) => x.field === "colour");
    assert.equal(p?.code, "unsupported_field");
    assert.equal(p?.sourceCode, "undeclared_field");
    return true;
  });
});

test("webhooks: verified, deduplicated by event ID, and they wake the runner", async () => {
  const secret = "whsec_test_secret_for_connect";
  const body = JSON.stringify({ specversion: "1.0", id: "evt_00000000000000000000000001", type: "order.created", source: "/v1/orders",
    subject: "ord_1", time: new Date().toISOString(), datacontenttype: "application/json", tubebeorg: "org_1", tubebeenv: "sandbox",
    tubebeschemaversion: "1", tubebecorrelationid: "c1", data: { object: {} } });
  const t = Math.floor(Date.now() / 1000);
  const sig = createHmac("sha256", secret).update(`${t}.${body}`).digest("hex");
  let woken = 0;
  const receive = webhookReceiver({ secrets: [secret], wake: () => woken++ });
  assert.equal((await receive(body, `t=${t},v1=${sig}`)).status, 204);
  assert.equal((await receive(body, `t=${t},v1=${sig}`)).status, 204);
  assert.equal(woken, 1);
  assert.equal((await receive(body, `t=${t},v1=${"0".repeat(64)}`)).status, 400);
});

test("tubebe-connect init: a scaffold whose fixtures pass and whose manifest is valid", () => {
  const dir = mkdtempSync(join(tmpdir(), "tubebe-connect-"));
  try {
    const out: string[] = [];
    assert.equal(main(["init", "acme-erp", "--dir", dir], (s) => out.push(s)), 0, out.join("\n"));
    const reports = runDir(join(dir, "templates"));
    assert.equal(reports.length, 1);
    assert.ok(passed(reports[0]!), reports[0]!.failures.join("\n"));
    assert.deepEqual(validateManifest(JSON.parse(readFileSync(join(dir, "manifest.json"), "utf8"))), []);
    assert.equal(main(["test", join(dir, "templates")], () => {}), 0);
    assert.equal(main(["manifest", join(dir, "manifest.json")], () => {}), 0);
    // never over what is there without --force
    assert.equal(main(["init", "acme-erp", "--dir", dir], () => {}), 1);
    assert.throws(() => scaffold({ system: "Acme ERP", dir }), /permanent name/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("the capability manifest follows the catalogue's rules", { skip: PLATFORM_ONLY }, () => {
  const good = JSON.parse(readFileSync(join(import.meta.dirname, "..", "..", "..", "internal", "connectkit", "catalogue", "testdata", "connectors", "acme-erp", "1.1.0.json"), "utf8"));
  assert.deepEqual(validateManifest(good), []);
  const codes = (m: unknown) => validateManifest(m).map((p) => `${p.field}:${p.code}`);
  assert.ok(codes({ ...good, documents: [{ ...good.documents[0], document: "payment" }] }).includes("documents[0].document:unknown_value"));
  assert.ok(codes({ ...good, deprecated_at: "2026-07-01", expires_at: "2027-01-01" }).includes("expires_at:at_least_12_months_after_deprecated_at"));
  assert.ok(codes({ ...good, extra: 1 }).includes("extra:unknown_field"));
});

test("connector errors keep the kit's names", () => {
  const p = problem("unmapped_unit", "CTN has no UN/ECE code", { field: "lines[0].uom" });
  assert.ok(p instanceof IntegrationProblem);
  assert.equal(p.primary.stage, "map");
  assert.equal(p.primary.source, "connection");
});

test("after a 429 the gateway's transport sends nothing on any path until Retry-After has passed (CC-21)", async () => {
  const { pacedFetch, retryAfterSeconds } = await import("../src/pace.ts");
  let now = 0;
  const waits: number[] = [];
  let limited = true;
  const fetch = pacedFetch(async () => {
    if (limited) { limited = false; return new Response("{}", { status: 429, headers: { "Retry-After": "2" } }); }
    return new Response("{}", { status: 200 });
  }, { now: () => now, sleep: async (ms) => { waits.push(ms); now += ms; } });
  await fetch(new Request("https://t.test/v1/offers/ofr_1", { method: "PATCH" }));
  now += 13;
  await fetch(new Request("https://t.test/v1/connections/con_1", { method: "PATCH" }));
  await fetch(new Request("https://t.test/v1/events"));
  assert.deepEqual(waits, [1_987]);
  assert.equal(retryAfterSeconds("soon"), undefined);
});

test("the gateway logs the X-Request-Id of every problem answer and names it in the problem (CC-07)", async () => {
  const said: string[] = [];
  const gateway = new TubebeGateway({
    connectionId: CON, accessToken: "test-token", baseUrl: "https://fake.tubebe.test/v1", maxRetries: 0, log: (m: string) => said.push(m),
    fetch: async () => new Response(JSON.stringify({ type: "about:blank", title: "Varies", detail: "Varies too", status: 503, code: "upstream_unavailable" }),
      { status: 503, headers: { "Content-Type": "application/problem+json", "X-Request-Id": "req_7" } }),
  } as ConstructorParameters<typeof TubebeGateway>[0]);
  await assert.rejects(gateway.gate(), (err: unknown) => err instanceof TransientProblem && err.message.includes("(X-Request-Id req_7)"));
  assert.deepEqual(said, [`Tubebe answered 503 upstream_unavailable to GET /v1/connections/${CON} (X-Request-Id req_7)`]);
});
