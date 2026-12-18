// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The published adapter contract: the interface every connector implements, Tubebe's own and partners' alike, so the
// same adapter runs in the customer's system, on an edge agent, or hosted by Tubebe's Connect runtime, with the runner,
// store and Tubebe client of this package.
//
//   - Every adapter: connect (validate credentials; return the external account's identity, so a second connection
//     to the same account is refused), capabilities (the manifest, tubebe.connector/1) and health.
//   - Tubebe -> system (order sink, and the answers of an order source): handles and applyEvent, for each event read
//     from the /events log (pushOrder, pushOrderResponse, pushDespatchAdvice, pushInvoice).
//   - System -> Tubebe (order source, stock): pullKinds, pull and applyRecord, from each kind's own cursor
//     (pullDocuments, pullOrderResponses, pullDespatchAdvices, pullSnapshot).
//
// The mapping is in templates (tubebe.mapping/1, MappingRuntime), never in code an integrator cannot read.

import type { DocumentType } from "./errors.ts";
import type { TubebeEvent, TubebeGateway } from "./gateway.ts";
import type { Manifest } from "./manifest.ts";
import type { MessageRecord, State, WriteRecord } from "./store.ts";

/** The external account behind the connection, for duplicate blocking (one connection per ERP account). */
export interface AdapterIdentity {
  system: string;
  /** Stable: an ERPNext site URL and company, an Odoo database and company. */
  account: string;
  display: string;
}

/** The declared part of the capability manifest: the catalogue file of this connector version. */
export type Capabilities = Manifest;

export interface InboundRecord {
  /** The pull kind: for example `item`, `sales-order`. */
  kind: string;
  /** The record's own identity in the system: `Sales Order/SAL-ORD-2026-00001`. */
  id: string;
  /** Its change version (`modified`, `write_date`). */
  version: string;
  document_number?: string;
  partner?: string;
  raw: unknown;
}

export interface PullCursor {
  modified: string;
  names: string[];
}

export interface ApplyOutcome {
  state: "applied" | "skipped";
  note?: string;
  dropped?: string[];
  document_number?: string;
  partner?: string;
  related?: string[];
}

export interface RunContext {
  gateway: TubebeGateway;
  connectionId: string;
  state: State;
  allowPartial: boolean;
  /** The durable record of a write made before under this key (idempotency beyond Tubebe's 24 hours). */
  findWrite(key: string): WriteRecord | undefined;
  recordWrite(key: string, ref: string): void;
  xref(key: string): string | undefined;
  setXref(key: string, value: string): void;
  log(message: string): void;
}

export interface Adapter {
  readonly system: string;
  /** The external account's stable identity (the store in idempotency keys). */
  readonly store: string;
  connect(): Promise<AdapterIdentity>;
  capabilities(): Capabilities;
  health(): Promise<{ ok: boolean; detail: string }>;

  /** Tubebe -> system. */
  handles(eventType: string): boolean;
  applyEvent(event: TubebeEvent, run: RunContext): Promise<ApplyOutcome>;
  /** The IntegrationException document type and number of an event, for exceptions. */
  describeEvent(event: TubebeEvent): { document_type: DocumentType; document_number?: string; related: string[] };

  /** System -> Tubebe, in this order. */
  pullKinds(): string[];
  pull(kind: string, since: PullCursor | undefined, limit: number): Promise<InboundRecord[]>;
  applyRecord(record: InboundRecord, run: RunContext): Promise<ApplyOutcome>;
  documentTypeOf(kind: string): DocumentType;
}

export type { MessageRecord };
