// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The sync runner: one pass over both directions. The Tubebe-hosted Connect runtime runs the same passes on its own
// schedule and store; an adapter runs unchanged in either.
//
//   1. Gate: the connector kit must be on and the connection active (TubebeGateway.gate). Otherwise nothing runs.
//   2. Tubebe -> system: the /events log from the stored commit-safe cursor (resumable after any stop; events are
//      at least once, so each is applied once by its ID). Webhooks, when used, only wake the runner early.
//   3. System -> Tubebe: each pull kind from its stored cursor (the record's change time and the names seen at it).
//   4. The sync result is reported on the connection (last_sync_at, last_sync_status and how long the pass took), from
//      which Tubebe measures the connection's latency and uptime (GET /connections/{id}/capabilities).
//
// Failures: a permanent problem (IntegrationProblem) is reported as an integration exception and the message is
// marked failed, so the stream moves on and a person resolves it (then `replay`). A transient problem stops that
// direction for this pass and is retried on the next; after maxAttempts it is dead-lettered with a
// connector_unavailable exception. Nothing is ever dropped silently.

import { sha256Hex, idempotencyKey } from "./idempotency.ts";
import { ConnectorStopped, IntegrationProblem, TransientProblem, type DocumentType, type ProblemDetail } from "./errors.ts";
import type { Adapter, ApplyOutcome, InboundRecord, RunContext } from "./adapter.ts";
import type { MessageRecord, State, Store } from "./store.ts";
import type { TubebeEvent, TubebeGateway } from "./gateway.ts";

export interface RunOptions {
  maxAttempts?: number;
  pageSize?: number;
  /** Stop after this many messages per direction in one pass (back-pressure). */
  maxMessages?: number;
  allowPartial?: boolean;
  directions?: ("outbound" | "inbound")[];
  log?: (message: string) => void;
}

/** What one message's processing came to, for a MessageLog. */
export interface MessageOutcome {
  message: MessageRecord;
  outcome: "succeeded" | "failed" | "retrying";
  /** The connector gave up: the message is dead-lettered. */
  final: boolean;
  startedAt: Date;
  latencyMs: number;
  problem?: { code: string; source: "tubebe" | "connection" | "source_system"; sourceCode?: string; detail?: string };
  describe: { document_type: DocumentType; document_number?: string; partner?: string; related: string[] };
  /** The event behind an outbound message (its correlation and trade). */
  event?: TubebeEvent;
}

/**
 * Where the runner records each message and attempt beyond its own store: ApiMessageLog records them on Tubebe
 * (/integration-messages), so the organisation sees every attempt in one place, and Tubebe dead-letters a message
 * on its final attempt (raising connector_unavailable itself).
 */
export interface MessageLog {
  record(o: MessageOutcome): Promise<void>;
  /** IDs of the messages a person asked to replay (state replay_requested on Tubebe). */
  replays?(): Promise<string[]>;
}

export interface RunReport {
  outbound: { applied: number; skipped: number; failed: number; retrying: number };
  inbound: { applied: number; skipped: number; failed: number; retrying: number };
  exceptions: number;
  stopped?: string;
}

const now = () => new Date().toISOString();

export class Runner {
  readonly adapter: Adapter;
  readonly gateway: TubebeGateway;
  readonly store: Store;
  readonly messageLog: MessageLog | undefined;
  #lastProblem: MessageOutcome["problem"] | undefined;
  constructor(adapter: Adapter, gateway: TubebeGateway, store: Store, messageLog?: MessageLog) {
    this.adapter = adapter;
    this.gateway = gateway;
    this.store = store;
    this.messageLog = messageLog;
  }

  #context(state: State, options: RunOptions): RunContext {
    const log = options.log ?? (() => {});
    return {
      gateway: this.gateway,
      connectionId: this.gateway.connectionId,
      state,
      allowPartial: options.allowPartial ?? false,
      findWrite: (key) => state.writes[key],
      recordWrite: (key, ref) => {
        state.writes[key] = { key, ref, at: now() };
      },
      xref: (key) => state.xref[key],
      setXref: (key, value) => {
        state.xref[key] = value;
      },
      log,
    };
  }

  async run(options: RunOptions = {}): Promise<RunReport> {
    const started = Date.now();
    const report: RunReport = {
      outbound: { applied: 0, skipped: 0, failed: 0, retrying: 0 },
      inbound: { applied: 0, skipped: 0, failed: 0, retrying: 0 },
      exceptions: 0,
    };
    const log = options.log ?? (() => {});
    try {
      await this.gateway.gate();
    } catch (err) {
      if (err instanceof ConnectorStopped) {
        report.stopped = err.message;
        log(err.message);
        return report;
      }
      throw err;
    }
    const state = await this.store.load();
    const run = this.#context(state, options);
    const directions = options.directions ?? ["outbound", "inbound"];
    try {
      if (directions.includes("outbound")) await this.#outbound(state, run, options, report);
      if (directions.includes("inbound")) await this.#inbound(state, run, options, report);
    } catch (err) {
      await this.store.save(state);
      if (err instanceof ConnectorStopped) {
        report.stopped = err.message;
        log(err.message);
        return report;
      }
      throw err;
    }
    await this.store.save(state);
    const failed = report.outbound.failed + report.inbound.failed;
    const retrying = report.outbound.retrying + report.inbound.retrying;
    try {
      await this.gateway.reportSync(failed + retrying === 0 ? "succeeded" : report.outbound.applied + report.inbound.applied > 0 ? "partial" : "failed",
        new Date(), Date.now() - started);
    } catch (err) {
      log(`could not record the sync on the connection: ${(err as Error).message}`);
    }
    return report;
  }

  async #outbound(state: State, run: RunContext, options: RunOptions, report: RunReport): Promise<void> {
    const max = options.maxMessages ?? 1000;
    let handled = 0;
    // Replays a person asked for on Tubebe join the local ones.
    for (const id of (await this.messageLog?.replays?.()) ?? []) {
      const msg = state.messages[id];
      if (msg && msg.direction === "outbound" && msg.state !== "replay") {
        delete state.applied_events[id];
        msg.attempts = 0;
        msg.state = "replay";
      }
    }
    // Replays first: events a person asked to run again (Runner.replay), read again by their ID.
    for (const msg of Object.values(state.messages)) {
      if (msg.direction !== "outbound" || msg.state !== "replay") continue;
      const event = await this.gateway.getEvent(msg.id);
      const outcome = await this.#process(state, run, options, report, {
        id: event.id,
        direction: "outbound",
        raw: event,
        describe: () => this.adapter.describeEvent(event),
        apply: () => this.adapter.applyEvent(event, run),
      });
      if (outcome === "retry") {
        msg.state = "replay";
        report.outbound.retrying++;
        return;
      }
      report.outbound[outcome]++;
      state.applied_events[event.id] = outcome;
      await this.store.save(state);
    }
    for (;;) {
      const page = await this.gateway.eventsPage(state.events_cursor, options.pageSize ?? 100);
      for (const event of page.data) {
        if (state.applied_events[event.id]) continue;
        if (!this.adapter.handles(event.type)) {
          state.applied_events[event.id] = "not_handled";
          continue;
        }
        const outcome = await this.#process(state, run, options, report, {
          id: event.id,
          direction: "outbound",
          raw: event,
          describe: () => this.adapter.describeEvent(event),
          apply: () => this.adapter.applyEvent(event, run),
        });
        if (outcome === "retry") {
          report.outbound.retrying++;
          return; // the cursor stays before this page; applied events are not applied twice
        }
        report.outbound[outcome]++;
        state.applied_events[event.id] = outcome;
        await this.store.save(state);
        if (++handled >= max) return;
      }
      if (page.next_cursor) state.events_cursor = page.next_cursor;
      await this.store.save(state);
      if (!page.has_more || page.data.length === 0) return;
    }
  }

  async #inbound(state: State, run: RunContext, options: RunOptions, report: RunReport): Promise<void> {
    const max = options.maxMessages ?? 1000;
    let handled = 0;
    for (const kind of this.adapter.pullKinds()) {
      for (;;) {
        const since = state.pull_cursors[kind];
        let records: InboundRecord[];
        try {
          records = await this.adapter.pull(kind, since, options.pageSize ?? 100);
        } catch (err) {
          // Reading the source system failed: transient stops the direction for this pass; permanent (for example a
          // permission the integration user lacks) is reported once and the other kinds still run.
          if (err instanceof TransientProblem) {
            report.inbound.retrying++;
            return;
          }
          if (err instanceof IntegrationProblem) {
            report.inbound.failed++;
            const id = `pull:${kind}`;
            const msg: MessageRecord = state.messages[id] ?? { id, direction: "inbound", sha256: sha256Hex(id), state: "failed", attempts: 0, updated_at: now() };
            msg.attempts++;
            msg.last_error = err.message;
            msg.sha256 = sha256Hex(err.message);
            state.messages[id] = msg;
            await this.#report(state, { id, direction: "inbound", describe: () => ({ document_type: this.adapter.documentTypeOf(kind), related: [] }) }, msg, err.problems.map((p) => ({ ...p, stage: "transport" as const })), report);
            break;
          }
          throw err;
        }
        const fresh = records.filter((r) => !(since && r.version === since.modified && since.names.includes(r.id)));
        if (fresh.length === 0) break;
        for (const record of fresh) {
          const outcome = await this.#process(state, run, options, report, {
            id: `${record.id}@${record.version}`,
            direction: "inbound",
            raw: record.raw,
            describe: () => ({ document_type: this.adapter.documentTypeOf(record.kind), ...(record.document_number ? { document_number: record.document_number } : {}), related: [], ...(record.partner ? { partner: record.partner } : {}) }),
            apply: () => this.adapter.applyRecord(record, run),
          });
          if (outcome === "retry") {
            report.inbound.retrying++;
            return;
          }
          report.inbound[outcome]++;
          advance(state, kind, record);
          await this.store.save(state);
          if (++handled >= max) return;
        }
        if (records.length < (options.pageSize ?? 100)) break;
      }
    }
  }

  async #process(
    state: State,
    run: RunContext,
    options: RunOptions,
    report: RunReport,
    m: {
      id: string;
      direction: "inbound" | "outbound";
      raw: unknown;
      describe: () => { document_type: DocumentType; document_number?: string; partner?: string; related: string[] };
      apply: () => Promise<ApplyOutcome>;
    },
  ): Promise<"applied" | "skipped" | "failed" | "retry"> {
    const startedAt = new Date();
    this.#lastProblem = undefined;
    const result = await this.#processOnce(state, run, options, report, m);
    if (this.messageLog) {
      const msg = state.messages[m.id]!;
      const o: MessageOutcome = {
        message: msg,
        outcome: result === "retry" ? "retrying" : result === "failed" ? "failed" : "succeeded",
        final: msg.state === "dead_lettered",
        startedAt,
        latencyMs: Date.now() - startedAt.getTime(),
        describe: m.describe(),
        ...(this.#lastProblem ? { problem: this.#lastProblem } : {}),
        ...(m.direction === "outbound" ? { event: m.raw as TubebeEvent } : {}),
      };
      try {
        await this.messageLog.record(o);
      } catch (err) {
        if (err instanceof ConnectorStopped) throw err;
        (options.log ?? (() => {}))(`could not record message ${m.id} on Tubebe: ${(err as Error).message}`);
      }
    }
    return result;
  }

  async #processOnce(
    state: State,
    run: RunContext,
    options: RunOptions,
    report: RunReport,
    m: {
      id: string;
      direction: "inbound" | "outbound";
      raw: unknown;
      describe: () => { document_type: DocumentType; document_number?: string; partner?: string; related: string[] };
      apply: () => Promise<ApplyOutcome>;
    },
  ): Promise<"applied" | "skipped" | "failed" | "retry"> {
    const sha = sha256Hex(JSON.stringify(m.raw));
    const msg: MessageRecord = state.messages[m.id] ?? { id: m.id, direction: m.direction, sha256: sha, state: "received", attempts: 0, updated_at: now() };
    msg.attempts++;
    msg.sha256 = sha;
    msg.updated_at = now();
    state.messages[m.id] = msg;
    try {
      const outcome = await m.apply();
      msg.state = outcome.state === "applied" ? (m.direction === "outbound" ? "delivered" : "applied") : "skipped";
      if (outcome.note) msg.note = outcome.note;
      if (outcome.document_number) msg.document_number = outcome.document_number;
      if (outcome.dropped?.length) msg.dropped_fields = outcome.dropped;
      delete msg.last_error;
      return outcome.state;
    } catch (err) {
      if (err instanceof ConnectorStopped) throw err;
      if (err instanceof TransientProblem) {
        msg.last_error = err.message;
        this.#lastProblem = { code: "connector_unavailable", source: err.source, detail: err.message.slice(0, 1000), ...(err.sourceCode ? { sourceCode: err.sourceCode } : {}) };
        if (err.held) {
          // Held by the organisation's spending cap (pause mode): not an attempt, never dead-lettered; the next pass
          // sends it again with the same Idempotency-Key.
          msg.attempts--;
          msg.state = "failed";
          return "retry";
        }
        if (msg.attempts < (options.maxAttempts ?? 5)) {
          msg.state = "failed";
          return "retry";
        }
        msg.state = "dead_lettered";
        // With a message log, Tubebe raises connector_unavailable itself on the final attempt (never twice).
        if (!this.messageLog) await this.#report(state, m, msg, [{ code: "connector_unavailable", stage: "transport", source: err.source, detail: `Gave up after ${msg.attempts} attempts: ${err.message}`, ...(err.sourceCode ? { sourceCode: err.sourceCode } : {}) }], report);
        else report.exceptions++;
        return "failed";
      }
      if (err instanceof IntegrationProblem) {
        msg.state = "failed";
        msg.last_error = err.message;
        const p = err.primary;
        this.#lastProblem = { code: p.code, source: p.source, detail: p.detail.slice(0, 1000), ...(p.sourceCode ? { sourceCode: p.sourceCode.slice(0, 100) } : {}) };
        await this.#report(state, m, msg, err.problems, report);
        return "failed";
      }
      // A bug in the connector: still never silent.
      this.#lastProblem = { code: "other", source: "connection", detail: `The connector failed: ${(err as Error).message}`.slice(0, 1000) };
      msg.state = "failed";
      msg.last_error = (err as Error).stack ?? String(err);
      await this.#report(state, m, msg, [{ code: "other", stage: "map", source: "connection", detail: `The connector failed: ${(err as Error).message}` }], report);
      return "failed";
    }
  }

  async #report(
    state: State,
    m: { id: string; direction: "inbound" | "outbound"; describe: () => { document_type: DocumentType; document_number?: string; partner?: string; related: string[] } },
    msg: MessageRecord,
    problems: ProblemDetail[],
    report: RunReport,
  ): Promise<void> {
    const p = problems[0]!;
    const dedup = `${m.id}|${msg.sha256}|${p.code}|${p.field ?? ""}`;
    if (state.reported_exceptions[dedup]) return;
    const d = m.describe();
    const detail = problems.length === 1 ? p.detail : `${problems.length} problems. ${problems.map((x, i) => `${i + 1}. ${x.field ? `${x.field}: ` : ""}${x.detail}`).join(" ")}`;
    const related = d.related.filter((id) => /^[a-z]{2,4}_[0-9A-HJKMNP-TV-Z]{26}$/.test(id)).slice(0, 20);
    const ixc = await this.gateway.reportException(
      {
        connection_id: this.gateway.connectionId,
        direction: m.direction,
        document_type: d.document_type,
        ...(d.document_number ? { document_number: d.document_number.slice(0, 100) } : {}),
        ...(d.partner ? { partner: d.partner.slice(0, 200) } : {}),
        stage: p.stage,
        code: p.code,
        detail: detail.slice(0, 1000),
        source: p.source,
        ...(p.sourceCode ? { source_code: p.sourceCode.slice(0, 100) } : {}),
        related,
        message_ref: { id: m.id.slice(0, 200), sha256: msg.sha256 },
      },
      { idempotencyKey: idempotencyKey(this.adapter.system, this.adapter.store, `exception:${sha256Hex(dedup)}`, "report") },
    );
    state.reported_exceptions[dedup] = ixc.id;
    report.exceptions++;
  }

  /**
   * Run a failed outbound message (an event, `evt_…`) again on the next pass, after a person fixed its cause. The
   * event is read again by its ID, so it does not matter that the cursor has moved on.
   */
  static async replay(store: Store, eventId: string): Promise<boolean> {
    const state = await store.load();
    const msg = state.messages[eventId];
    if (!msg || msg.direction !== "outbound") return false;
    delete state.applied_events[eventId];
    msg.attempts = 0;
    msg.state = "replay";
    await store.save(state);
    return true;
  }

  /**
   * Pull one kind again from a point in time (inbound replay). Records already applied are applied idempotently:
   * every write carries the same derived key and the durable write record.
   */
  static async rewind(store: Store, kind: string, modified: string): Promise<void> {
    const state = await store.load();
    state.pull_cursors[kind] = { modified, names: [] };
    await store.save(state);
  }
}

function advance(state: State, kind: string, record: InboundRecord): void {
  const cur = state.pull_cursors[kind];
  if (cur && cur.modified === record.version) cur.names.push(record.id);
  else state.pull_cursors[kind] = { modified: record.version, names: [record.id] };
}

export type { TubebeEvent };
