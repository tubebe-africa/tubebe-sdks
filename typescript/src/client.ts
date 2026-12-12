// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
import createClient, { type Client, type FetchResponse, type MaybeOptionalInit } from "openapi-fetch";
import type { HttpMethod, MediaType, PathsWithMethod, RequiredKeysOf } from "openapi-typescript-helpers";

import { ClientCredentialsTokenSource, StaticTokenSource } from "./auth.ts";
import { ApiError, TubebeError } from "./errors.ts";
import type { components, paths } from "./generated/schema.ts";
import { DEFAULT_RETRY, type RetryOptions, type TokenSource, createTransport } from "./transport.ts";

export const SDK_VERSION = "0.2.0";

export type Environment = "sandbox" | "production";

/**
 * API base URL and Tubebe ID token endpoint of each environment. Credentials are never valid across them.
 *
 * The sandbox default is the `tubebe-keys` realm, which issues the keys made in the developer console
 * (developers.tubebe.africa/console). A sandbox key Tubebe issued by invitation uses realm `tubebe`: pass
 * `tokenUrl: "https://sandbox-auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token"` (or set
 * `TUBEBE_TOKEN_URL`).
 */
export const ENVIRONMENTS: Record<Environment, { baseUrl: string; tokenUrl: string }> = {
  sandbox: {
    baseUrl: "https://sandbox.tubebe.africa/v1",
    tokenUrl: "https://sandbox-auth.tubebe.africa/realms/tubebe-keys/protocol/openid-connect/token",
  },
  production: {
    baseUrl: "https://api.tubebe.africa/v1",
    tokenUrl: "https://auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token",
  },
};

export interface TubebeOptions {
  /** Default `sandbox`. */
  environment?: Environment;
  /** OAuth 2.0 client credentials (a system integration). Keep the secret on a server, never in a browser or app. */
  clientId?: string;
  clientSecret?: string;
  /** Space-separated scopes to request; default: all the client is granted. */
  scope?: string;
  /** Instead of client credentials: a bearer token, or a function returning the current one. */
  accessToken?: string | (() => string | Promise<string>);
  /** Override the environment's API base URL (for example a mock server). */
  baseUrl?: string;
  /** Override the environment's token endpoint. */
  tokenUrl?: string;
  /** `Tubebe-Version` sent on every call (for example `2026-10-01`); default: the version pinned to the key. */
  version?: string;
  /** Retries after the first attempt for retryable requests (default 3). */
  maxRetries?: number;
  /** Fine-tune the retry backoff. */
  retry?: Partial<RetryOptions>;
  /** Per-attempt timeout in milliseconds (default 30 000). */
  timeoutMs?: number;
  /** Custom fetch (default: globalThis.fetch). */
  fetch?: (input: Request) => Promise<Response>;
  /** Appended to the SDK's User-Agent. */
  userAgent?: string;
}

// The init argument of a call: optional when the operation has no required parameter or body (as in openapi-fetch).
type InitParam<Init> = RequiredKeysOf<Init> extends never ? [(Init & { [key: string]: unknown })?] : [Init & { [key: string]: unknown }];

/** A successful call: the parsed body and the raw response (headers such as ETag and Idempotent-Replayed). */
export type Result<R> = R extends { data: infer D; error?: never } ? { data: D; response: Response } : never;

export type Method<M extends HttpMethod> = <P extends PathsWithMethod<paths, M>, Init extends MaybeOptionalInit<paths[P], M>>(
  url: P,
  ...init: InitParam<Init>
) => Promise<Result<FetchResponse<Operation<P, M>, Init, MediaType>>>;

type Operation<P extends keyof paths, M extends HttpMethod> = paths[P][M & keyof paths[P]] extends infer O extends Record<string | number, any> ? O : never;

type GetPath = PathsWithMethod<paths, "get">;
type JsonOk<P extends GetPath> = paths[P]["get"] extends { responses: { 200: { content: { "application/json": infer B } } } } ? B : never;
/** The list operations: GET paths whose 200 body is a page (`data`, `has_more`, `next_cursor`). */
export type ListPath = { [P in GetPath]: JsonOk<P> extends { data: unknown[]; has_more: boolean } ? P : never }[GetPath];
/** The item type of a list operation. */
export type ListItem<P extends ListPath> = JsonOk<P> extends { data: (infer I)[] } ? I : never;

/** Schema types, for example `Schemas["Order"]`. */
export type Schemas = components["schemas"];

/**
 * The Tubebe API client.
 *
 * `GET`, `POST`, `PUT`, `PATCH` and `DELETE` take a path of the contract and its typed parameters and body, return
 * `{ data, response }`, and throw `ApiError` (RFC 9457 problem) on any 4xx or 5xx. `raw` is the underlying
 * openapi-fetch client (`{ data, error, response }`, no throwing), sharing the same auth, idempotency and retries.
 */
export class Tubebe {
  readonly raw: Client<paths>;
  readonly baseUrl: string;
  readonly environment: Environment;

  readonly GET: Method<"get">;
  readonly POST: Method<"post">;
  readonly PUT: Method<"put">;
  readonly PATCH: Method<"patch">;
  readonly DELETE: Method<"delete">;

  constructor(options: TubebeOptions = {}) {
    const environment = options.environment ?? "sandbox";
    if (!(environment in ENVIRONMENTS)) throw new TubebeError(`unknown environment ${JSON.stringify(environment)}: sandbox or production`);
    const env = ENVIRONMENTS[environment];
    const fetchImpl = options.fetch ?? ((input: Request) => globalThis.fetch(input));
    const retry: RetryOptions = { ...DEFAULT_RETRY, ...options.retry, ...(options.maxRetries !== undefined ? { maxRetries: options.maxRetries } : {}) };
    const timeoutMs = options.timeoutMs ?? 30_000;
    const userAgent = `tubebe-sdk-typescript/${SDK_VERSION}${options.userAgent ? ` ${options.userAgent}` : ""}`;

    let tokenSource: TokenSource;
    if (options.accessToken !== undefined) {
      tokenSource = new StaticTokenSource(options.accessToken);
    } else if (options.clientId && options.clientSecret) {
      tokenSource = new ClientCredentialsTokenSource({
        clientId: options.clientId,
        clientSecret: options.clientSecret,
        tokenUrl: options.tokenUrl ?? env.tokenUrl,
        scope: options.scope,
        fetch: fetchImpl,
        retry,
        timeoutMs,
        userAgent,
      });
    } else {
      throw new TubebeError("Tubebe needs clientId and clientSecret (or accessToken)");
    }

    const defaultHeaders: Record<string, string> = { "User-Agent": userAgent };
    if (options.version) defaultHeaders["Tubebe-Version"] = options.version;

    this.environment = environment;
    this.baseUrl = options.baseUrl ?? env.baseUrl;
    this.raw = createClient<paths>({
      baseUrl: this.baseUrl,
      fetch: createTransport({ fetch: fetchImpl, tokenSource, retry, timeoutMs, defaultHeaders }),
    });
    this.GET = ((url: string, init?: object) => this.#call("get", url, init)) as Method<"get">;
    this.POST = ((url: string, init?: object) => this.#call("post", url, init)) as Method<"post">;
    this.PUT = ((url: string, init?: object) => this.#call("put", url, init)) as Method<"put">;
    this.PATCH = ((url: string, init?: object) => this.#call("patch", url, init)) as Method<"patch">;
    this.DELETE = ((url: string, init?: object) => this.#call("delete", url, init)) as Method<"delete">;
  }

  /**
   * A client configured from the environment: TUBEBE_CLIENT_ID, TUBEBE_CLIENT_SECRET, TUBEBE_ENVIRONMENT
   * (sandbox or production; default sandbox), and optionally TUBEBE_BASE_URL, TUBEBE_TOKEN_URL, TUBEBE_VERSION.
   * `overrides` win over the environment.
   */
  static fromEnv(overrides: TubebeOptions = {}, env: Record<string, string | undefined> = processEnv()): Tubebe {
    const pick = (k: string) => (env[k] === "" ? undefined : env[k]);
    return new Tubebe({
      environment: pick("TUBEBE_ENVIRONMENT") as Environment | undefined,
      clientId: pick("TUBEBE_CLIENT_ID"),
      clientSecret: pick("TUBEBE_CLIENT_SECRET"),
      baseUrl: pick("TUBEBE_BASE_URL"),
      tokenUrl: pick("TUBEBE_TOKEN_URL"),
      version: pick("TUBEBE_VERSION"),
      ...overrides,
    });
  }

  /**
   * Every item of a list operation, page after page (cursor pagination). Pass the same parameters as to `GET`;
   * `limit` sets the page size.
   *
   *   for await (const order of tubebe.paginate("/orders", { params: { query: { status: "accepted" } } })) { ... }
   */
  async *paginate<P extends ListPath, Init extends MaybeOptionalInit<paths[P], "get">>(url: P, ...init: InitParam<Init>): AsyncGenerator<ListItem<P>, void, undefined> {
    for await (const page of this.pages<P, Init>(url, ...init)) yield* page.data;
  }

  /** The pages of a list operation, each `{ data, has_more, next_cursor }`. */
  async *pages<P extends ListPath, Init extends MaybeOptionalInit<paths[P], "get">>(
    url: P,
    ...init: InitParam<Init>
  ): AsyncGenerator<{ data: ListItem<P>[]; has_more: boolean; next_cursor?: string | null }, void, undefined> {
    const base = (init[0] ?? {}) as { params?: { query?: Record<string, unknown> } & Record<string, unknown> } & Record<string, unknown>;
    let cursor = base.params?.query?.cursor as string | undefined;
    for (;;) {
      const query = { ...base.params?.query, ...(cursor !== undefined ? { cursor } : {}) };
      const { data } = await this.#call("get", url, { ...base, params: { ...base.params, query } });
      const page = data as { data: ListItem<P>[]; has_more: boolean; next_cursor?: string | null };
      yield page;
      if (!page.has_more || !page.next_cursor) return;
      if (page.next_cursor === cursor) throw new TubebeError(`${url}: next_cursor did not advance (${cursor})`);
      cursor = page.next_cursor;
    }
  }

  /**
   * Upload a delivery photo or signature (POST /files). `data` is the image; `contentType` must match it.
   * The file ID goes into the delivery's `proof` (photo_file_ids, signature_file_id).
   */
  async uploadFile(
    purpose: "delivery_photo" | "delivery_signature",
    data: Blob | ArrayBuffer | Uint8Array,
    contentType: "image/jpeg" | "image/png",
    options: { idempotencyKey?: string } = {},
  ): Promise<{ data: Schemas["File"]; response: Response }> {
    const headers: Record<string, string> = { "Content-Type": contentType };
    if (options.idempotencyKey) headers["Idempotency-Key"] = options.idempotencyKey;
    const result = await this.#call("post", "/files", {
      params: { query: { purpose } },
      // The contract types binary bodies as strings (format: binary); the bytes are sent as they are.
      body: data,
      bodySerializer: (b: unknown) => b,
      headers,
    });
    return result as { data: Schemas["File"]; response: Response };
  }

  async #call(method: HttpMethod, url: string, init: object | undefined): Promise<{ data: unknown; response: Response }> {
    const request = this.raw.request as unknown as (m: HttpMethod, u: string, i?: object) => Promise<{ data?: unknown; error?: unknown; response: Response }>;
    const r = await request(method, url, init);
    if (!r.response.ok) throw new ApiError(r.response, r.error);
    return { data: r.data, response: r.response };
  }
}

/** True when the API replayed a stored response for a repeated Idempotency-Key instead of applying the write again. */
export function wasReplayed(response: Response): boolean {
  return response.headers.get("Idempotent-Replayed") === "true";
}

/** The `ETag` of a response (an object's version), to send back as `If-Match` on an update. */
export function etag(response: Response): string | undefined {
  return response.headers.get("ETag") ?? undefined;
}

/** Where the caller stands with its rate limit (the `RateLimit-*` headers on every authenticated response). */
export interface RateLimit {
  /** The burst: requests the client can make at once with a full bucket. */
  limit: number;
  /** Requests left in the bucket now. */
  remaining: number;
  /** Seconds until the bucket is full again. */
  reset: number;
  /** The policy, `<burst>;w=1;burst=<burst>;rate=<requests per second>`. */
  policy?: string;
}

/** The rate-limit headers of a response, or `undefined` when it carries none. */
export function rateLimit(response: Response): RateLimit | undefined {
  const h = response.headers;
  const limit = h.get("RateLimit-Limit");
  const remaining = h.get("RateLimit-Remaining");
  const reset = h.get("RateLimit-Reset");
  if (limit === null || remaining === null || reset === null) return undefined;
  return { limit: Number(limit), remaining: Number(remaining), reset: Number(reset), policy: h.get("RateLimit-Policy") ?? undefined };
}

function processEnv(): Record<string, string | undefined> {
  return (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env ?? {};
}
