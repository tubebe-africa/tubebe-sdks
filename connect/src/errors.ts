// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// A connector never swallows a problem: a permanent one becomes an integration exception (IntegrationProblem), a
// transient one is retried with backoff and then dead-lettered (TransientProblem), and some stop the connector
// (ConnectorStopped). The names and fields are those of the local connector kit (connectors/kit), so a connector
// moves to this package by changing its imports.

/** The codes a connector may report (POST /integration-exceptions, IntegrationExceptionReport.code). */
export type ExceptionCode =
  | "unknown_gtin"
  | "unmapped_unit"
  | "order_not_found"
  | "state_conflict"
  | "price_change_not_supported"
  | "duplicate_document"
  | "unsupported_field"
  | "connector_unavailable"
  | "connector_auth_expired"
  | "period_closed"
  | "other";

export type ExceptionStage = "transport" | "parse" | "validate" | "map" | "apply" | "deliver";
export type ExceptionSource = "tubebe" | "connection" | "source_system";

/** The trade documents an exception names (IntegrationException.document_type): never a payment. */
export type DocumentType =
  | "order" | "order_response" | "despatch_advice" | "receipt_advice" | "invoice" | "credit_note" | "product" | "offer"
  | "stock" | "shipment" | "delivery" | "other";

export interface ProblemDetail {
  code: ExceptionCode;
  stage: ExceptionStage;
  source: ExceptionSource;
  /** For a person: what went wrong and what to do. Plain language, at most 1000 characters. */
  detail: string;
  /** The external system's (or Tubebe's) own code, verbatim. */
  sourceCode?: string;
  /** The field that caused it, in the template's notation (lines[2].quantity.unit). */
  field?: string;
}

/** A permanent problem: retrying the same message gives the same answer. It is reported as an integration exception. */
export class IntegrationProblem extends Error {
  readonly problems: ProblemDetail[];
  constructor(problems: ProblemDetail | ProblemDetail[]) {
    const list = Array.isArray(problems) ? problems : [problems];
    super(list.map((p) => `${p.code}${p.field ? ` (${p.field})` : ""}: ${p.detail}`).join("; "));
    this.name = "IntegrationProblem";
    this.problems = list;
  }
  get primary(): ProblemDetail {
    return this.problems[0]!;
  }
}

/** A transient problem (network, 429, 5xx, a lock): retried, then dead-lettered as connector_unavailable. */
export class TransientProblem extends Error {
  readonly source: ExceptionSource;
  readonly sourceCode: string | undefined;
  readonly retryAfterSeconds: number | undefined;
  /**
   * Held, not failed: Tubebe refused the write before making it because the organisation's spending cap is reached in
   * pause mode (409 spending_cap_reached). The runner keeps the item, never counts the attempt and never dead-letters
   * it: the next pass sends it again with the same Idempotency-Key, and it goes through once the cap allows.
   */
  readonly held: boolean;
  constructor(message: string, options: { source: ExceptionSource; sourceCode?: string; retryAfterSeconds?: number; held?: boolean; cause?: unknown }) {
    super(message, { cause: options.cause });
    this.name = "TransientProblem";
    this.source = options.source;
    this.sourceCode = options.sourceCode;
    this.retryAfterSeconds = options.retryAfterSeconds;
    this.held = options.held ?? false;
  }
}

/** The connector must stop: the kit is off, the connection is disabled, credentials were refused, or it is misconfigured. */
export class ConnectorStopped extends Error {
  readonly reason: "kit_disabled" | "connection_disabled" | "connection_contained" | "auth_failed" | "not_configured";
  constructor(reason: ConnectorStopped["reason"], message: string) {
    super(message);
    this.name = "ConnectorStopped";
    this.reason = reason;
  }
}

export function problem(code: ExceptionCode, detail: string, extra: Partial<Omit<ProblemDetail, "code" | "detail">> = {}): IntegrationProblem {
  return new IntegrationProblem({ code, detail, stage: extra.stage ?? "map", source: extra.source ?? "connection", ...extra });
}
