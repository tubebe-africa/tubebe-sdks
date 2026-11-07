// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
import { NetworkError } from "./errors.ts";

/** What the transport needs from a token source: a current token, and a way to drop one the API refused. */
export interface TokenSource {
  token(): Promise<string>;
  invalidate(token: string): void;
}

export interface RetryOptions {
  /** Retries after the first attempt (default 3). 0 disables retries. */
  maxRetries: number;
  /** First backoff step (default 500 ms); doubles per attempt, with jitter. */
  baseDelayMs: number;
  /** Ceiling of one backoff step (default 8 s). */
  maxDelayMs: number;
  /** A `Retry-After` longer than this (default 60 s) is not waited for: the 429 or 503 is returned to the caller. */
  maxRetryAfterMs: number;
}

export const DEFAULT_RETRY: RetryOptions = { maxRetries: 3, baseDelayMs: 500, maxDelayMs: 8_000, maxRetryAfterMs: 60_000 };

export interface TransportOptions {
  fetch: (input: Request) => Promise<Response>;
  tokenSource?: TokenSource;
  retry: RetryOptions;
  /** Per-attempt timeout (default 30 s). */
  timeoutMs: number;
  /** Headers added to every request unless the request sets them (Tubebe-Version, User-Agent). */
  defaultHeaders: Record<string, string>;
  /** For tests. */
  sleep?: (ms: number) => Promise<void>;
  random?: () => number;
  now?: () => number;
}

/** Statuses that may pass by themselves: timeouts, rate limits and server errors (unless the problem says otherwise). */
const RETRYABLE_STATUS = new Set([408, 425, 429, 500, 502, 503, 504]);
const IDEMPOTENT_METHODS = new Set(["GET", "HEAD", "OPTIONS", "PUT", "DELETE"]);

/**
 * Problem codes that no retry can fix, whatever their status: the answer is returned at once. `not_configured` (503):
 * the feature is switched off in this environment and stays off until it is configured; `serial_space_exhausted`
 * (503): the request itself must change.
 */
export const PERMANENT_PROBLEMS: ReadonlySet<string> = new Set(["not_configured", "serial_space_exhausted"]);

/** Problem codes that pass by themselves although their status is not 5xx: `request_in_progress` (409), the first
 * request with the same Idempotency-Key is still running; repeating it gets that request's answer. */
export const TRANSIENT_PROBLEMS: ReadonlySet<string> = new Set(["request_in_progress"]);

/**
 * Whether a failed answer is transient, so that repeating the same request may succeed: a 408, 425, 429 or 5xx whose
 * problem code is not permanent, or a problem code that is transient by nature (`request_in_progress`).
 */
export function isTransient(status: number, code?: string): boolean {
  if (code !== undefined && PERMANENT_PROBLEMS.has(code)) return false;
  if (code !== undefined && TRANSIENT_PROBLEMS.has(code)) return true;
  return RETRYABLE_STATUS.has(status);
}

/** The `code` of an RFC 9457 problem answer, read from a copy (the answer stays readable); undefined otherwise. */
async function problemCode(response: Response): Promise<string | undefined> {
  if (!(response.headers.get("Content-Type") ?? "").includes("json")) return undefined;
  try {
    const body: unknown = await response.clone().json();
    const code = body !== null && typeof body === "object" ? (body as { code?: unknown }).code : undefined;
    return typeof code === "string" ? code : undefined;
  } catch {
    return undefined;
  }
}

/**
 * A request may be retried when repeating it cannot apply it twice: idempotent methods, and POSTs that carry an
 * `Idempotency-Key` (the API replays the stored response for a repeated key). PATCH is never retried.
 */
export function isRetryableRequest(method: string, headers: Headers): boolean {
  const m = method.toUpperCase();
  return IDEMPOTENT_METHODS.has(m) || (m === "POST" && headers.has("Idempotency-Key"));
}

/** Whether a status may be transient at all (the problem code decides: isTransient). */
export function isRetryableStatus(status: number): boolean {
  return RETRYABLE_STATUS.has(status) || status === 409;
}

/** `Retry-After` as milliseconds (delay-seconds or an HTTP date); undefined when absent or unreadable. */
export function parseRetryAfter(value: string | null, now: number = Date.now()): number | undefined {
  if (value === null || value.trim() === "") return undefined;
  const v = value.trim();
  if (/^\d+$/.test(v)) return Number(v) * 1000;
  const at = Date.parse(v);
  return Number.isNaN(at) ? undefined : Math.max(0, at - now);
}

/** Exponential backoff with jitter: base·2^attempt, capped, scaled into [50%, 100%]. */
export function backoffMs(attempt: number, retry: RetryOptions, random: () => number = Math.random): number {
  const step = Math.min(retry.maxDelayMs, retry.baseDelayMs * 2 ** attempt);
  return Math.round(step * (0.5 + random() / 2));
}

const sleeper = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

/**
 * A fetch function that adds what every Tubebe call needs: the bearer token (fetched and refreshed by the token
 * source; one retry with a new token on 401), an `Idempotency-Key` on every POST that has none (the same key on every
 * retry), default headers, a per-attempt timeout, and retries of transient failures only (isTransient: 408, 425, 429
 * and 5xx, and 409 request_in_progress; never a permanent problem such as 503 not_configured), with exponential
 * backoff and jitter or the answer's `Retry-After`, and on connection failures, for retryable requests only.
 */
export function createTransport(opts: TransportOptions): (input: Request) => Promise<Response> {
  const sleep = opts.sleep ?? sleeper;
  const random = opts.random ?? Math.random;
  const now = opts.now ?? Date.now;

  return async function tubebeFetch(request: Request): Promise<Response> {
    const method = request.method.toUpperCase();
    const headers = new Headers(request.headers);
    for (const [name, value] of Object.entries(opts.defaultHeaders)) {
      if (!headers.has(name)) headers.set(name, value);
    }
    if (method === "POST" && !headers.has("Idempotency-Key")) headers.set("Idempotency-Key", crypto.randomUUID());
    // Buffered once, so every attempt sends the same bytes.
    const body = request.body === null ? undefined : await request.arrayBuffer();
    const retryable = isRetryableRequest(method, headers);
    let refreshedToken = false;

    for (let attempt = 0; ; attempt++) {
      let token: string | undefined;
      if (opts.tokenSource) {
        token = await opts.tokenSource.token();
        headers.set("Authorization", `Bearer ${token}`);
      }
      const signal = opts.timeoutMs > 0 ? AbortSignal.any([request.signal, AbortSignal.timeout(opts.timeoutMs)]) : request.signal;
      let response: Response;
      try {
        response = await opts.fetch(new Request(request.url, { method, headers, body, signal, redirect: request.redirect }));
      } catch (err) {
        if (request.signal.aborted) throw err; // cancelled by the caller: not ours to retry
        if (retryable && attempt < opts.retry.maxRetries) {
          await sleep(backoffMs(attempt, opts.retry, random));
          continue;
        }
        throw new NetworkError(`${method} ${request.url}: ${err instanceof Error ? err.message : String(err)}`, { cause: err });
      }

      // An expired or revoked token: fetch a new one and repeat once. A 401 means nothing was applied.
      if (response.status === 401 && opts.tokenSource && token !== undefined && !refreshedToken) {
        refreshedToken = true;
        opts.tokenSource.invalidate(token);
        await response.body?.cancel();
        attempt--;
        continue;
      }

      if (retryable && attempt < opts.retry.maxRetries && isRetryableStatus(response.status) && isTransient(response.status, await problemCode(response))) {
        const retryAfter = parseRetryAfter(response.headers.get("Retry-After"), now());
        if (retryAfter === undefined || retryAfter <= opts.retry.maxRetryAfterMs) {
          await response.body?.cancel();
          await sleep(retryAfter ?? backoffMs(attempt, opts.retry, random));
          continue;
        }
      }
      return response;
    }
  };
}
