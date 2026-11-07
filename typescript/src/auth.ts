// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
import { AuthenticationError, NetworkError } from "./errors.ts";
import { type RetryOptions, type TokenSource, backoffMs, isRetryableStatus, parseRetryAfter } from "./transport.ts";

export interface ClientCredentialsOptions {
  clientId: string;
  clientSecret: string;
  /** Tubebe ID token endpoint of the environment. */
  tokenUrl: string;
  /** Space-separated scopes; default: every scope the client is granted. */
  scope?: string;
  fetch: (input: Request) => Promise<Response>;
  retry: RetryOptions;
  timeoutMs: number;
  userAgent?: string;
  sleep?: (ms: number) => Promise<void>;
  now?: () => number;
}

/**
 * OAuth 2.0 client credentials against Tubebe ID. The token is cached and fetched again shortly before it expires
 * (or when the API refuses it); concurrent callers share one token request.
 */
export class ClientCredentialsTokenSource implements TokenSource {
  readonly #opts: ClientCredentialsOptions;
  #token: string | undefined;
  #refreshAt = 0;
  #inflight: Promise<string> | undefined;

  constructor(opts: ClientCredentialsOptions) {
    this.#opts = opts;
  }

  async token(): Promise<string> {
    const now = (this.#opts.now ?? Date.now)();
    if (this.#token !== undefined && now < this.#refreshAt) return this.#token;
    this.#inflight ??= this.#fetchToken().finally(() => {
      this.#inflight = undefined;
    });
    return this.#inflight;
  }

  invalidate(token: string): void {
    if (this.#token === token) {
      this.#token = undefined;
      this.#refreshAt = 0;
    }
  }

  async #fetchToken(): Promise<string> {
    const o = this.#opts;
    const sleep = o.sleep ?? ((ms: number) => new Promise<void>((r) => setTimeout(r, ms)));
    const form = new URLSearchParams({ grant_type: "client_credentials", client_id: o.clientId, client_secret: o.clientSecret });
    if (o.scope) form.set("scope", o.scope);
    for (let attempt = 0; ; attempt++) {
      const headers: Record<string, string> = { "Content-Type": "application/x-www-form-urlencoded", Accept: "application/json" };
      if (o.userAgent) headers["User-Agent"] = o.userAgent;
      let res: Response;
      try {
        res = await o.fetch(new Request(o.tokenUrl, { method: "POST", headers, body: form.toString(), signal: AbortSignal.timeout(o.timeoutMs) }));
      } catch (err) {
        if (attempt < o.retry.maxRetries) {
          await sleep(backoffMs(attempt, o.retry));
          continue;
        }
        throw new NetworkError(`token request to ${o.tokenUrl} failed: ${err instanceof Error ? err.message : String(err)}`, { cause: err });
      }
      if (isRetryableStatus(res.status) && attempt < o.retry.maxRetries) {
        const wait = parseRetryAfter(res.headers.get("Retry-After"));
        if (wait === undefined || wait <= o.retry.maxRetryAfterMs) {
          await res.body?.cancel();
          await sleep(wait ?? backoffMs(attempt, o.retry));
          continue;
        }
      }
      const text = await res.text();
      let body: { access_token?: unknown; expires_in?: unknown; error?: string; error_description?: string } = {};
      try {
        body = JSON.parse(text);
      } catch {
        /* not JSON: reported below */
      }
      if (!res.ok || typeof body.access_token !== "string") {
        throw new AuthenticationError(
          `Tubebe ID refused the client credentials (${res.status}${body.error ? ` ${body.error}` : ""}${body.error_description ? `: ${body.error_description}` : ""})`,
          { status: res.status, error: body.error, errorDescription: body.error_description },
        );
      }
      const lifetimeMs = (typeof body.expires_in === "number" ? body.expires_in : 300) * 1000;
      // Refresh before expiry: 30 s early, or a tenth of the lifetime for short-lived tokens.
      this.#refreshAt = (o.now ?? Date.now)() + lifetimeMs - Math.min(30_000, lifetimeMs / 10);
      this.#token = body.access_token;
      return body.access_token;
    }
  }
}

/** A fixed token, or a function that returns the current one (for callers that manage tokens themselves). */
export class StaticTokenSource implements TokenSource {
  readonly #get: () => string | Promise<string>;
  constructor(token: string | (() => string | Promise<string>)) {
    this.#get = typeof token === "function" ? token : () => token;
  }
  async token(): Promise<string> {
    return this.#get();
  }
  invalidate(): void {}
}
