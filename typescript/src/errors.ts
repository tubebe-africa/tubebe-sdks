// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
import type { components } from "./generated/schema.ts";

/** RFC 9457 problem details, as the API returns them (`application/problem+json`). */
export type Problem = components["schemas"]["Problem"];
/** One entry of `Problem.errors` (422 `validation_failed`). */
export type FieldError = NonNullable<Problem["errors"]>[number];

/** Base class of every error the SDK throws. */
export class TubebeError extends Error {
  constructor(message: string, options?: { cause?: unknown }) {
    super(message, options);
    this.name = "TubebeError";
  }
}

/**
 * The API answered with a 4xx or 5xx status. Branch on `code` (stable), never on `title` or `detail`.
 * `requestId` is what support needs to trace the call.
 */
export class ApiError extends TubebeError {
  readonly status: number;
  /** Stable machine-readable code, for example `validation_failed` or `order_not_accepting`. `http_<status>` when the body was not a problem document. */
  readonly code: string;
  readonly title: string | undefined;
  readonly detail: string | undefined;
  readonly type: string | undefined;
  readonly instance: string | undefined;
  readonly requestId: string | undefined;
  /** The code's page in the error dictionary (`GET /errors` lists every code). */
  readonly docUrl: string | undefined;
  /** What to do next, in plain words. Show it to people; never branch on it. */
  readonly suggestedAction: string | undefined;
  /** Who must act: `tubebe` (fix the request), `connection` (an integration connection) or `source_system` (the system behind it). */
  readonly errorSource: Problem["error_source"];
  /** The integration connection the problem was raised for, when `errorSource` is not `tubebe`. */
  readonly connectionId: string | undefined;
  /** The source system's own error code, verbatim, when `errorSource` is `source_system`. */
  readonly sourceCode: string | undefined;
  /** Field errors of a 422 `validation_failed`; empty otherwise. */
  readonly errors: FieldError[];
  /** The parsed problem document, when the body was one. */
  readonly problem: Problem | undefined;
  /** The response body as received (parsed JSON when it was JSON). */
  readonly body: unknown;
  /** Seconds to wait before retrying (429 and some 503 responses), from `Retry-After`. */
  readonly retryAfter: number | undefined;
  readonly response: Response;

  constructor(response: Response, body: unknown) {
    const problem = isProblem(body) ? body : undefined;
    const code = problem?.code ?? `http_${response.status}`;
    super(`${response.status} ${code}${problem?.detail ? `: ${problem.detail}` : problem?.title ? `: ${problem.title}` : ""}`);
    this.name = "ApiError";
    this.status = response.status;
    this.code = code;
    this.title = problem?.title;
    this.detail = problem?.detail;
    this.type = problem?.type;
    this.instance = problem?.instance;
    this.requestId = problem?.request_id ?? response.headers.get("X-Request-Id") ?? undefined;
    this.docUrl = problem?.doc_url;
    this.suggestedAction = problem?.suggested_action;
    this.errorSource = problem?.error_source;
    this.connectionId = problem?.connection_id;
    this.sourceCode = problem?.source_code;
    this.errors = problem?.errors ?? [];
    this.problem = problem;
    this.body = body;
    const ra = Number(response.headers.get("Retry-After"));
    this.retryAfter = response.headers.has("Retry-After") && Number.isFinite(ra) ? ra : undefined;
    this.response = response;
  }
}

/** The token endpoint (Tubebe ID) refused the client credentials or could not be reached. */
export class AuthenticationError extends TubebeError {
  readonly status: number | undefined;
  /** OAuth 2.0 error code, for example `invalid_client`. */
  readonly error: string | undefined;
  readonly errorDescription: string | undefined;

  constructor(message: string, details: { status?: number; error?: string; errorDescription?: string; cause?: unknown } = {}) {
    super(message, { cause: details.cause });
    this.name = "AuthenticationError";
    this.status = details.status;
    this.error = details.error;
    this.errorDescription = details.errorDescription;
  }
}

/** The request never got an HTTP response (DNS, TLS, connection reset, timeout), after any retries. */
export class NetworkError extends TubebeError {
  constructor(message: string, options?: { cause?: unknown }) {
    super(message, options);
    this.name = "NetworkError";
  }
}

/** True when `err` is an ApiError, optionally with the given `code`. */
export function isApiError(err: unknown, code?: string): err is ApiError {
  return err instanceof ApiError && (code === undefined || err.code === code);
}

function isProblem(body: unknown): body is Problem {
  return typeof body === "object" && body !== null && typeof (body as { code?: unknown }).code === "string";
}
