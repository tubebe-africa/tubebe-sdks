// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
/** Unit tests of the hand-written layer: tokens, Idempotency-Key, retries, errors, pagination. No network. */
import assert from "node:assert/strict";
import { test } from "node:test";

import {
  ApiError,
  AuthenticationError,
  NetworkError,
  PERMANENT_PROBLEMS,
  Tubebe,
  createTransport,
  etag,
  isApiError,
  isTransient,
  parseRetryAfter,
  rateLimit,
  wasReplayed,
} from "../src/index.ts";
import { DEFAULT_RETRY, type TokenSource } from "../src/transport.ts";

const BASE = "https://api.test/v1";
const TOKEN_URL = "https://auth.test/token";

type Handler = (req: Request, body: string) => Response | Promise<Response>;

/** A fake fetch: the token endpoint answers with numbered tokens; API calls go to `api`, recorded in order. */
function fake(api: Handler, opts: { expiresIn?: number; tokenStatus?: number } = {}) {
  const calls: { method: string; url: string; headers: Headers; body: string }[] = [];
  let tokens = 0;
  const fetch = async (req: Request): Promise<Response> => {
    const body = await req.text();
    if (req.url === TOKEN_URL) {
      tokens++;
      if (opts.tokenStatus) return Response.json({ error: "invalid_client", error_description: "bad secret" }, { status: opts.tokenStatus });
      return Response.json({ access_token: `tok-${tokens}`, expires_in: opts.expiresIn ?? 300, token_type: "Bearer" });
    }
    calls.push({ method: req.method, url: req.url, headers: req.headers, body });
    return api(req, body);
  };
  return { fetch, calls, tokenCount: () => tokens };
}

function client(f: { fetch: (r: Request) => Promise<Response> }, extra: object = {}) {
  return new Tubebe({ clientId: "c", clientSecret: "s", baseUrl: BASE, tokenUrl: TOKEN_URL, fetch: f.fetch, retry: { baseDelayMs: 1, maxDelayMs: 2 }, ...extra });
}

const problem = (status: number, code: string, extra: object = {}, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify({ type: `https://developers.tubebe.africa/errors/${code}`, title: code, status, code, ...extra }), {
    status,
    headers: { "Content-Type": "application/problem+json", ...headers },
  });

const org = { id: "org_01J9Z3K8Q4W7T2M5N6P8R0S1V3", object: "organization", legal_name: "Acme" };

test("client credentials: one token, sent as Bearer, reused across calls", async () => {
  const f = fake(() => Response.json(org));
  const tb = client(f);
  const { data } = await tb.GET("/organizations/me");
  await tb.GET("/organizations/me");
  assert.equal(data.id, org.id);
  assert.equal(f.tokenCount(), 1);
  assert.equal(f.calls[0]?.headers.get("Authorization"), "Bearer tok-1");
  assert.match(f.calls[0]?.headers.get("User-Agent") ?? "", /^tubebe-sdk-typescript\//);
});

test("token refreshed before expiry", async () => {
  const f = fake(() => Response.json(org), { expiresIn: 0 });
  const tb = client(f);
  await tb.GET("/organizations/me");
  await tb.GET("/organizations/me");
  assert.equal(f.tokenCount(), 2);
});

test("401 from the API: new token, request repeated once", async () => {
  let n = 0;
  const f = fake(() => (n++ === 0 ? problem(401, "unauthorized") : Response.json(org)));
  const { data } = await client(f).GET("/organizations/me");
  assert.equal(data.id, org.id);
  assert.deepEqual(f.calls.map((c) => c.headers.get("Authorization")), ["Bearer tok-1", "Bearer tok-2"]);
});

test("token endpoint refusal is an AuthenticationError", async () => {
  const f = fake(() => Response.json(org), { tokenStatus: 401 });
  await assert.rejects(client(f).GET("/organizations/me"), (e: unknown) => e instanceof AuthenticationError && e.error === "invalid_client" && e.status === 401);
});

test("POST gets an Idempotency-Key, the same on every retry", async () => {
  let n = 0;
  const f = fake(() => (n++ < 2 ? problem(503, "unavailable") : Response.json({ id: "loc_1" }, { status: 201 })));
  const { data, response } = await client(f).POST("/locations", { body: { name: "Shop", kind: "store" } });
  assert.equal(data.id, "loc_1");
  assert.equal(response.status, 201);
  assert.equal(f.calls.length, 3);
  const keys = f.calls.map((c) => c.headers.get("Idempotency-Key"));
  assert.match(keys[0] ?? "", /^[0-9a-f-]{36}$/);
  assert.ok(keys.every((k) => k === keys[0]), "same key on every attempt");
  assert.ok(f.calls.every((c) => c.body === JSON.stringify({ name: "Shop", kind: "store" })), "same body on every attempt");
});

test("a caller's Idempotency-Key is kept; each call without one gets a new key", async () => {
  const f = fake(() => Response.json({ id: "loc_1" }, { status: 201, headers: { "Idempotent-Replayed": "true" } }));
  const tb = client(f);
  const r = await tb.POST("/locations", { body: { name: "Shop", kind: "store" }, params: { header: { "Idempotency-Key": "draft-42-confirm" } } });
  await tb.POST("/locations", { body: { name: "Shop", kind: "store" } });
  await tb.POST("/locations", { body: { name: "Shop", kind: "store" } });
  assert.equal(f.calls[0]?.headers.get("Idempotency-Key"), "draft-42-confirm");
  assert.notEqual(f.calls[1]?.headers.get("Idempotency-Key"), f.calls[2]?.headers.get("Idempotency-Key"));
  assert.equal(wasReplayed(r.response), true);
});

test("etag and rateLimit read the declared response headers", async () => {
  const headers = { ETag: '"v3"', "RateLimit-Limit": "40", "RateLimit-Remaining": "39", "RateLimit-Reset": "1", "RateLimit-Policy": "40;w=1;burst=40;rate=20" };
  const f = fake(() => Response.json({ id: "loc_1" }, { headers }));
  const { response } = await client(f).GET("/locations/{location_id}", { params: { path: { location_id: "loc_1" } } });
  assert.equal(etag(response), '"v3"');
  assert.deepEqual(rateLimit(response), { limit: 40, remaining: 39, reset: 1, policy: "40;w=1;burst=40;rate=20" });
  assert.equal(wasReplayed(response), false);
  const bare = await client(fake(() => Response.json({ id: "loc_1" }))).GET("/locations/{location_id}", { params: { path: { location_id: "loc_1" } } });
  assert.equal(etag(bare.response), undefined);
  assert.equal(rateLimit(bare.response), undefined);
});

test("PATCH is not retried on 5xx", async () => {
  const f = fake(() => problem(503, "unavailable"));
  await assert.rejects(
    client(f).PATCH("/locations/{location_id}", { params: { path: { location_id: "loc_1" }, header: { "If-Match": '"3"' } }, body: { name: "x" } }),
    (e: unknown) => isApiError(e, "unavailable") && e.status === 503,
  );
  assert.equal(f.calls.length, 1);
  assert.equal(f.calls[0]?.headers.get("If-Match"), '"3"');
});

test("GET retried on connection failure; PATCH fails with NetworkError", async () => {
  let n = 0;
  const f = fake(() => {
    if (n++ === 0) throw new TypeError("fetch failed");
    return Response.json(org);
  });
  const { data } = await client(f).GET("/organizations/me");
  assert.equal(data.id, org.id);
  const g = fake(() => {
    throw new TypeError("fetch failed");
  });
  await assert.rejects(client(g).PATCH("/products/{product_id}", { params: { path: { product_id: "prd_1" } }, body: {} }), NetworkError);
  assert.equal(g.calls.length, 1);
});

test("429: waits Retry-After, then retries", async () => {
  const slept: number[] = [];
  let n = 0;
  const transport = createTransport({
    fetch: async () => (n++ === 0 ? problem(429, "rate_limited", {}, { "Retry-After": "2" }) : new Response("{}")),
    retry: DEFAULT_RETRY,
    timeoutMs: 0,
    defaultHeaders: {},
    sleep: async (ms) => {
      slept.push(ms);
    },
  });
  const res = await transport(new Request(`${BASE}/orders`));
  assert.equal(res.status, 200);
  assert.deepEqual(slept, [2000]);
});

test("429 with a Retry-After beyond the limit is returned, as an ApiError with retryAfter", async () => {
  const f = fake(() => problem(429, "rate_limited", {}, { "Retry-After": "120" }));
  await assert.rejects(client(f).GET("/orders"), (e: unknown) => isApiError(e, "rate_limited") && e.retryAfter === 120);
  assert.equal(f.calls.length, 1);
});

test("503 not_configured is permanent: returned at once, never retried (GET and keyed POST)", async () => {
  const f = fake(() => problem(503, "not_configured", { detail: "Webhooks are not configured in this environment yet." }));
  await assert.rejects(client(f).GET("/orders"), (e: unknown) => isApiError(e, "not_configured") && e.status === 503);
  assert.equal(f.calls.length, 1);
  const g = fake(() => problem(503, "not_configured", {}, { "Retry-After": "1" }));
  await assert.rejects(client(g).POST("/locations", { body: { name: "Shop", kind: "store" } }), (e: unknown) => isApiError(e, "not_configured"));
  assert.equal(g.calls.length, 1, "a Retry-After does not make a permanent problem transient");
  const h = fake(() => problem(503, "serial_space_exhausted"));
  await assert.rejects(client(h).GET("/orders"), (e: unknown) => isApiError(e, "serial_space_exhausted"));
  assert.equal(h.calls.length, 1);
});

test("a transient 503 is retried with backoff, honouring Retry-After", async () => {
  const slept: number[] = [];
  let n = 0;
  const transport = createTransport({
    fetch: async () => {
      n++;
      if (n === 1) return problem(503, "identity_provider_unavailable", {}, { "Retry-After": "3" });
      if (n === 2) return problem(503, "identity_provider_unavailable");
      return new Response("{}");
    },
    retry: DEFAULT_RETRY,
    timeoutMs: 0,
    defaultHeaders: {},
    random: () => 1,
    sleep: async (ms) => {
      slept.push(ms);
    },
  });
  const res = await transport(new Request(`${BASE}/orders`));
  assert.equal(res.status, 200);
  assert.deepEqual(slept, [3000, 1000], "Retry-After first, then the backoff step of attempt 1 (500 ms doubled)");
});

test("409 request_in_progress on a keyed POST is retried with the same key; other conflicts are not", async () => {
  let n = 0;
  const f = fake(() => (n++ === 0 ? problem(409, "request_in_progress") : Response.json({ id: "loc_1" }, { status: 201, headers: { "Idempotent-Replayed": "true" } })));
  const { data, response } = await client(f).POST("/locations", { body: { name: "Shop", kind: "store" } });
  assert.equal(data.id, "loc_1");
  assert.equal(wasReplayed(response), true);
  assert.equal(f.calls.length, 2);
  assert.equal(f.calls[0]?.headers.get("Idempotency-Key"), f.calls[1]?.headers.get("Idempotency-Key"));
  const g = fake(() => problem(409, "idempotency_key_reused"));
  await assert.rejects(client(g).POST("/locations", { body: { name: "Shop", kind: "store" } }), (e: unknown) => isApiError(e, "idempotency_key_reused"));
  assert.equal(g.calls.length, 1);
});

test("a 5xx that is not a problem document is still transient", async () => {
  let n = 0;
  const f = fake(() => (n++ === 0 ? new Response("upstream timeout", { status: 504, headers: { "Content-Type": "text/plain" } }) : Response.json(org)));
  const { data } = await client(f).GET("/organizations/me");
  assert.equal(data.id, org.id);
  assert.equal(f.calls.length, 2);
});

test("isTransient: permanent codes win over the status; transient codes over 4xx", () => {
  assert.equal(isTransient(503, "not_configured"), false);
  assert.equal(isTransient(500, "serial_space_exhausted"), false);
  assert.equal(isTransient(503, "identity_provider_unavailable"), true);
  assert.equal(isTransient(503), true);
  assert.equal(isTransient(429, "rate_limited"), true);
  assert.equal(isTransient(409, "request_in_progress"), true);
  assert.equal(isTransient(409, "idempotency_key_reused"), false);
  assert.equal(isTransient(422, "validation_failed"), false);
  assert.ok(PERMANENT_PROBLEMS.has("not_configured"));
});

test("retries stop after maxRetries", async () => {
  const f = fake(() => problem(502, "bad_gateway"));
  await assert.rejects(client(f, { maxRetries: 2 }).GET("/orders"), (e: unknown) => isApiError(e) && e.status === 502);
  assert.equal(f.calls.length, 3);
});

test("problem+json becomes a typed ApiError", async () => {
  const f = fake(() =>
    problem(422, "validation_failed", { detail: "1 field", request_id: "req-1", errors: [{ field: "lines[0].quantity.value", code: "must_be_positive" }] }),
  );
  const err = await client(f)
    .POST("/orders", { body: { supplier_id: "org_1", currency: "KES", lines: [] } })
    .then(() => undefined, (e: unknown) => e);
  assert.ok(err instanceof ApiError);
  assert.equal(err.code, "validation_failed");
  assert.equal(err.status, 422);
  assert.equal(err.requestId, "req-1");
  assert.deepEqual(err.errors, [{ field: "lines[0].quantity.value", code: "must_be_positive" }]);
  assert.match(err.message, /422 validation_failed: 1 field/);
});

test("problem extension members (doc_url, suggested_action, error_source, connection_id, source_code) are exposed", async () => {
  const f = fake(() =>
    problem(409, "invalid_state", {
      doc_url: "https://developers.tubebe.africa/errors/invalid_state",
      suggested_action: "Fetch the order and check its status.",
      error_source: "source_system",
      connection_id: "con_1",
      source_code: "ODOO-E42",
    }),
  );
  const err = await client(f, { maxRetries: 0 }).GET("/orders").then(() => undefined, (e: unknown) => e);
  assert.ok(err instanceof ApiError);
  assert.equal(err.docUrl, "https://developers.tubebe.africa/errors/invalid_state");
  assert.equal(err.suggestedAction, "Fetch the order and check its status.");
  assert.equal(err.errorSource, "source_system");
  assert.equal(err.connectionId, "con_1");
  assert.equal(err.sourceCode, "ODOO-E42");
});

test("non-problem error bodies still give an ApiError", async () => {
  const f = fake(() => new Response("upstream timeout", { status: 504, headers: { "X-Request-Id": "abc" } }));
  await assert.rejects(client(f, { maxRetries: 0 }).GET("/orders"), (e: unknown) => isApiError(e, "http_504") && e.requestId === "abc");
});

test("paginate follows next_cursor and keeps the filters", async () => {
  const pages: Record<string, object> = {
    "": { data: [{ id: "ord_1" }, { id: "ord_2" }], has_more: true, next_cursor: "c1" },
    c1: { data: [{ id: "ord_3" }], has_more: true, next_cursor: "c2" },
    c2: { data: [], has_more: false, next_cursor: null },
  };
  const f = fake((req) => Response.json(pages[new URL(req.url).searchParams.get("cursor") ?? ""]));
  const ids: string[] = [];
  for await (const order of client(f).paginate("/orders", { params: { query: { status: "accepted", limit: 2 } } })) ids.push(order.id);
  assert.deepEqual(ids, ["ord_1", "ord_2", "ord_3"]);
  assert.equal(f.calls.length, 3);
  for (const c of f.calls) {
    const q = new URL(c.url).searchParams;
    assert.equal(q.get("status"), "accepted");
    assert.equal(q.get("limit"), "2");
  }
});

test("default headers: Tubebe-Version; a per-call value wins; no organisation header", async () => {
  const f = fake(() => Response.json(org));
  const tb = client(f, { version: "2026-10-01" });
  await tb.GET("/organizations/me");
  await tb.GET("/organizations/me", { params: { header: { "Tubebe-Version": "2026-11-01" } } });
  assert.equal(f.calls[0]?.headers.get("Tubebe-Version"), "2026-10-01");
  assert.equal(f.calls[0]?.headers.get("Tubebe-Organization"), null); // withdrawn: the organisation comes from the credential
  assert.equal(f.calls[1]?.headers.get("Tubebe-Version"), "2026-11-01");
});

test("environments: sandbox by default; production by name", () => {
  const f = fake(() => Response.json(org));
  assert.equal(new Tubebe({ clientId: "c", clientSecret: "s", fetch: f.fetch }).baseUrl, "https://sandbox.tubebe.africa/v1");
  assert.equal(new Tubebe({ clientId: "c", clientSecret: "s", environment: "production", fetch: f.fetch }).baseUrl, "https://api.tubebe.africa/v1");
  assert.equal(Tubebe.fromEnv({}, { TUBEBE_CLIENT_ID: "c", TUBEBE_CLIENT_SECRET: "s", TUBEBE_ENVIRONMENT: "production" }).environment, "production");
  assert.throws(() => new Tubebe({}), /clientId and clientSecret/);
});

test("accessToken instead of client credentials", async () => {
  const f = fake(() => Response.json(org));
  const tb = new Tubebe({ accessToken: async () => "user-token", baseUrl: BASE, fetch: f.fetch });
  await tb.GET("/organizations/me");
  assert.equal(f.calls[0]?.headers.get("Authorization"), "Bearer user-token");
  assert.equal(f.tokenCount(), 0);
});

test("uploadFile sends the bytes with their content type", async () => {
  const f = fake(() => Response.json({ id: "fil_1", object: "file" }, { status: 201 }));
  const bytes = new Uint8Array([0x89, 0x50, 0x4e, 0x47]);
  const { data } = await client(f).uploadFile("delivery_photo", bytes, "image/png");
  assert.equal(data.id, "fil_1");
  assert.equal(f.calls[0]?.headers.get("Content-Type"), "image/png");
  assert.equal(new URL(f.calls[0]?.url ?? "").searchParams.get("purpose"), "delivery_photo");
  assert.ok(f.calls[0]?.headers.get("Idempotency-Key"));
});

test("parseRetryAfter: seconds and HTTP dates", () => {
  assert.equal(parseRetryAfter("3"), 3000);
  assert.equal(parseRetryAfter(null), undefined);
  assert.equal(parseRetryAfter("Thu, 01 Jan 2026 00:00:10 GMT", Date.parse("Thu, 01 Jan 2026 00:00:00 GMT")), 10_000);
  assert.equal(parseRetryAfter("soon"), undefined);
});

test("concurrent calls share one token request", async () => {
  const f = fake(() => Response.json(org));
  const tb = client(f);
  await Promise.all([tb.GET("/organizations/me"), tb.GET("/organizations/me"), tb.GET("/organizations/me")]);
  assert.equal(f.tokenCount(), 1);
});

test("a static token source is never invalidated into a loop", async () => {
  const source: TokenSource = { token: async () => "t", invalidate: () => {} };
  let n = 0;
  const transport = createTransport({ fetch: async () => (n++, problem(401, "unauthorized")), tokenSource: source, retry: DEFAULT_RETRY, timeoutMs: 0, defaultHeaders: {} });
  const res = await transport(new Request(`${BASE}/orders`));
  assert.equal(res.status, 401);
  assert.equal(n, 2, "one repeat with a fresh token, then the 401 is returned");
});

test("paginate refuses a cursor that does not advance", async () => {
  const f = fake(() => Response.json({ data: [{ id: "ord_1" }], has_more: true, next_cursor: "same" }));
  const seen: string[] = [];
  await assert.rejects(async () => {
    for await (const o of client(f).paginate("/orders")) seen.push(o.id);
  }, /did not advance/);
  assert.equal(f.calls.length, 2);
});
