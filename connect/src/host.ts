// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The Connect runtime's host: runs many connections' runners in one process, each on its own schedule, woken early
// by a webhook, backing off when a pass fails, and recording every message and attempt on Tubebe so the organisation
// sees them (GET /v1/integration-messages, and health in GET /v1/connections/{id}/capabilities).
//
// It is the process the Tubebe-hosted runtime runs (one image, a worker per connection), and a customer or partner
// can run the same host for its own connectors. One connection's slow system or failing pass never delays another's.

import { idempotencyKey, sha256Hex } from "./idempotency.ts";
import type { MessageLog, MessageOutcome, RunOptions, RunReport, Runner } from "./runner.ts";
import type { Schemas, TubebeGateway } from "./gateway.ts";
import { ConnectorStopped } from "./errors.ts";

const STATE: Record<string, NonNullable<Schemas["IntegrationMessageCreate"]["state"]>> = {
  received: "received",
  mapped: "mapped",
  applied: "applied",
  delivered: "delivered",
  skipped: "skipped",
  failed: "failed",
  dead_lettered: "failed",
  replay: "failed",
};

/** Records messages and attempts on Tubebe for one connection. */
export class ApiMessageLog implements MessageLog {
  readonly gateway: TubebeGateway;
  readonly backend: string;
  readonly adapter: string | undefined;
  readonly #ids = new Map<string, string>();

  /** backend: what an attempt reaches (the external system's endpoint); adapter: its name and version. */
  constructor(gateway: TubebeGateway, options: { backend: string; adapter?: string }) {
    this.gateway = gateway;
    this.backend = options.backend;
    this.adapter = options.adapter;
  }

  async record(o: MessageOutcome): Promise<void> {
    const m = o.message;
    const ev = o.event as (Schemas["Event"] & { tubebecorrelationid?: string; tubebetradeid?: string }) | undefined;
    const body: Schemas["IntegrationMessageCreate"] = {
      connection_id: this.gateway.connectionId,
      external_id: m.id.slice(0, 200),
      direction: m.direction,
      sha256: m.sha256,
      state: STATE[m.state] ?? "received",
      document_type: o.describe.document_type,
      dropped_fields: m.dropped_fields ?? [],
    };
    if (m.template) body.template = m.template;
    const docNumber = m.document_number ?? o.describe.document_number;
    if (docNumber) body.document_number = docNumber.slice(0, 100);
    if (o.describe.partner) body.partner = o.describe.partner.slice(0, 200);
    if (m.last_error) body.last_error = m.last_error.slice(0, 1000);
    if (ev) {
      if (/^evt_[0-9A-HJKMNP-TV-Z]{26}$/.test(ev.id)) body.event_id = ev.id;
      if (ev.tubebecorrelationid) body.correlation_id = ev.tubebecorrelationid.slice(0, 100);
      if (ev.tubebetradeid && /^trd_[0-9A-HJKMNP-TV-Z]{26}$/.test(ev.tubebetradeid)) body.trade_id = ev.tubebetradeid;
    }
    const key = (step: string) => idempotencyKey("tubebe-connect", this.gateway.connectionId, sha256Hex(m.id), `${step}:${m.attempts}`);
    let id = this.#ids.get(m.id);
    const saved = await this.gateway.recordMessage(body, { idempotencyKey: key("message") });
    id = saved.id;
    this.#ids.set(m.id, id);
    const attempt: Schemas["IntegrationMessageAttemptCreate"] = {
      backend: this.backend,
      started_at: o.startedAt.toISOString(),
      latency_ms: Math.max(0, Math.min(86_400_000, Math.round(o.latencyMs))),
      outcome: o.outcome,
    };
    if (this.adapter) attempt.adapter = this.adapter;
    if (m.template) attempt.template = m.template;
    if (o.outcome !== "succeeded") {
      attempt.problem = { code: (o.problem?.code ?? "other").slice(0, 100), source: o.problem?.source ?? "connection" };
      if (o.problem?.sourceCode) attempt.problem.source_code = o.problem.sourceCode.slice(0, 100);
      if (o.problem?.detail) attempt.problem.detail = o.problem.detail.slice(0, 1000);
      if (o.final) attempt.final = true;
    }
    await this.gateway.recordAttempt(id, attempt, { idempotencyKey: key("attempt") });
  }

  async replays(): Promise<string[]> {
    return (await this.gateway.messagesInState("replay_requested")).filter((m) => m.direction === "outbound").map((m) => m.external_id);
  }
}

export interface HostedConnection {
  runner: Runner;
  /** Between passes when all is well. */
  intervalMs: number;
  options?: RunOptions;
}

export interface HostReport {
  connectionId: string;
  report?: RunReport;
  error?: string;
  nextInMs: number;
}

/** Runs each connection's passes on its own timer; wake() runs one early. */
export class ConnectHost {
  readonly #workers = new Map<string, { c: HostedConnection; timer?: ReturnType<typeof setTimeout>; running: boolean; failures: number; again: boolean; stopped: boolean }>();
  readonly #onPass: (r: HostReport) => void;
  readonly #maxBackoffMs: number;

  constructor(options: { onPass?: (r: HostReport) => void; maxBackoffMs?: number } = {}) {
    this.#onPass = options.onPass ?? (() => {});
    this.#maxBackoffMs = options.maxBackoffMs ?? 15 * 60_000;
  }

  add(c: HostedConnection): void {
    const id = c.runner.gateway.connectionId;
    if (this.#workers.has(id)) throw new Error(`connection ${id} is hosted already`);
    this.#workers.set(id, { c, running: false, failures: 0, again: false, stopped: false });
    this.#schedule(id, 0);
  }

  /** Runs a pass for the connection now (a webhook arrived); a pass in progress runs once more when it ends. */
  wake(connectionId: string): void {
    const w = this.#workers.get(connectionId);
    if (!w || w.stopped) return;
    if (w.running) {
      w.again = true;
      return;
    }
    this.#schedule(connectionId, 0);
  }

  stop(): void {
    for (const w of this.#workers.values()) {
      w.stopped = true;
      if (w.timer) clearTimeout(w.timer);
    }
  }

  /** Runs one pass of a connection and returns when the next is due (tests and the scheduler). */
  async passOnce(connectionId: string): Promise<HostReport> {
    const w = this.#workers.get(connectionId);
    if (!w) throw new Error(`connection ${connectionId} is not hosted`);
    w.running = true;
    let out: HostReport;
    try {
      const report = await w.c.runner.run(w.c.options);
      const bad = report.outbound.retrying + report.inbound.retrying > 0;
      w.failures = bad ? w.failures + 1 : 0;
      if (report.stopped) w.stopped = true;
      out = { connectionId, report, nextInMs: this.#delay(w.c.intervalMs, w.failures) };
    } catch (err) {
      if (err instanceof ConnectorStopped) w.stopped = true;
      w.failures++;
      out = { connectionId, error: (err as Error).message, nextInMs: this.#delay(w.c.intervalMs, w.failures) };
    } finally {
      w.running = false;
    }
    this.#onPass(out);
    return out;
  }

  #delay(interval: number, failures: number): number {
    if (failures === 0) return interval;
    const backoff = Math.min(this.#maxBackoffMs, interval * 2 ** Math.min(failures, 10));
    return Math.round(backoff * (0.5 + Math.random() / 2)); // jitter, so many connections never retry in step
  }

  #schedule(id: string, ms: number): void {
    const w = this.#workers.get(id);
    if (!w || w.stopped) return;
    if (w.timer) clearTimeout(w.timer);
    w.timer = setTimeout(async () => {
      const r = await this.passOnce(id);
      if (w.stopped) return;
      if (w.again) {
        w.again = false;
        this.#schedule(id, 0);
      } else this.#schedule(id, r.nextInMs);
    }, ms);
    w.timer.unref?.();
  }
}
