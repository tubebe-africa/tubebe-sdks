// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The connector's durable state: the /events cursor, the source system's pull cursors, the events already applied,
// every write made (the durable idempotency record that outlives Tubebe's 24-hour replay), the message log and the
// exceptions already reported.
//
// Store is the interface; MemoryStore (tests) and FileStore (one JSON file per connection, written atomically: temp
// file and rename) are the editions here. The Tubebe-hosted Connect runtime implements the same interface on its
// message store, so an adapter never knows where its state lives.

import { mkdir, readFile, rename, writeFile } from "node:fs/promises";
import { dirname } from "node:path";

export type MessageState = "received" | "mapped" | "applied" | "delivered" | "skipped" | "failed" | "dead_lettered" | "replay";

export interface MessageRecord {
  /** The message: `evt_…` for an outbound event, `<doctype>:<name>:<version>` for an inbound record. */
  id: string;
  direction: "inbound" | "outbound";
  template?: string;
  document_number?: string;
  sha256: string;
  state: MessageState;
  attempts: number;
  last_error?: string;
  /** Fields left out under allow_partial: exact. */
  dropped_fields?: string[];
  /** Why it was skipped (not a document this connection handles, already applied, its own echo). */
  note?: string;
  updated_at: string;
}

export interface WriteRecord {
  /** The idempotency key the write was made with. */
  key: string;
  /** What it created or updated: a Tubebe ID (`ord_…`) or an external record (`Sales Order/SAL-ORD-2026-00001`). */
  ref: string;
  at: string;
}

export interface State {
  events_cursor?: string;
  pull_cursors: Record<string, { modified: string; names: string[] }>;
  applied_events: Record<string, string>;
  writes: Record<string, WriteRecord>;
  messages: Record<string, MessageRecord>;
  reported_exceptions: Record<string, string>;
  /** Cross-references learnt at run time (Tubebe ID <-> external record), beside those in the profile. */
  xref: Record<string, string>;
}

export interface Store {
  load(): Promise<State>;
  save(state: State): Promise<void>;
}

export function emptyState(): State {
  return { pull_cursors: {}, applied_events: {}, writes: {}, messages: {}, reported_exceptions: {}, xref: {} };
}

export class MemoryStore implements Store {
  state: State = emptyState();
  async load(): Promise<State> {
    return structuredClone(this.state);
  }
  async save(state: State): Promise<void> {
    this.state = structuredClone(state);
  }
}

export class FileStore implements Store {
  readonly path: string;
  constructor(path: string) {
    this.path = path;
  }
  async load(): Promise<State> {
    try {
      return { ...emptyState(), ...(JSON.parse(await readFile(this.path, "utf8")) as Partial<State>) };
    } catch (err) {
      if ((err as NodeJS.ErrnoException).code === "ENOENT") return emptyState();
      throw err;
    }
  }
  async save(state: State): Promise<void> {
    await mkdir(dirname(this.path), { recursive: true });
    const tmp = `${this.path}.${process.pid}.tmp`;
    await writeFile(tmp, `${JSON.stringify(state, null, 1)}\n`, { mode: 0o600 });
    await rename(tmp, this.path);
  }
}
