// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Idempotency keys and operation IDs from the source system's natural identity: `<system>:<store>:<record>:<version>`.
//
//   system  the connector's permanent name (erpnext, odoo, zoho-books);
//   store   the external account (an ERPNext site, an Odoo database), so two connections never collide;
//   record  the record's own identity (doctype and name, model and id);
//   version what makes this write distinct: the record's change version (modified, write_date) for an update, or a
//           fixed step name (create, accept, dispatch) for a write that must happen once per record.
//
// Tubebe replays an Idempotency-Key for 24 hours only, so a connector also keeps a durable record of every write it
// made (Store, `writes`), and business-number uniqueness (409 duplicate_number) is the third line of defence. Keys are
// 8 to 255 characters; a longer one is hashed, keeping a readable prefix.

import { createHash } from "node:crypto";

export function sha256Hex(data: string | Uint8Array): string {
  return createHash("sha256").update(data).digest("hex");
}

const SAFE = /[^A-Za-z0-9._:-]/g;

function part(value: string | number): string {
  return String(value).trim().replace(SAFE, "_");
}

/** `<system>:<store>:<record>:<version>`, at most max characters (255 for Idempotency-Key, 128 for operation_id). */
export function idempotencyKey(system: string, store: string, record: string, version: string | number, max = 255): string {
  const key = [system, store, record, version].map(part).join(":");
  if (key.length <= max && key.length >= 8) return key;
  const digest = sha256Hex([system, store, record, String(version)].join("\u0000"));
  return `${part(system)}:h:${digest}`.slice(0, max);
}

/** A stock movement's operation_id (8 to 128 characters, the same derivation). */
export function operationId(system: string, store: string, record: string, version: string | number): string {
  return idempotencyKey(system, store, record, version, 128);
}

/** A batch_id for /products/batches and /offers/batches (8 to 100 characters of [A-Za-z0-9._:-]). */
export function batchId(system: string, store: string, kind: string, contents: unknown): string {
  return `${part(system)}:${part(kind)}:${sha256Hex(`${store}\u0000${JSON.stringify(contents)}`).slice(0, 48)}`.slice(0, 100);
}

/** The key of a CloudEvent from a partner platform: `ce:<hash(source, id)>`. */
export function cloudEventKey(source: string, id: string): string {
  return `ce:${sha256Hex(`${source}\u0000${id}`)}`;
}
