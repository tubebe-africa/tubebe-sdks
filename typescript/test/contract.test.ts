// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
/**
 * Contract tests: every operation of the contract, sent through the SDK to a mock server generated from the same
 * contract (Stoplight Prism at TUBEBE_MOCK_URL, so a request that breaks the contract is answered with 422 and listed
 * in the sl-violations header). Each response must parse. The requests come from contract/requests.json (built from
 * the contract); the tokens from a local OAuth stub, so the client-credentials flow runs too.
 */
import assert from "node:assert/strict";
import { createServer } from "node:http";
import type { AddressInfo } from "node:net";
import { readFileSync } from "node:fs";
import { after, before, test } from "node:test";

import { ApiError, Tubebe } from "../src/index.ts";

interface Fixture {
  operationId: string;
  method: "GET" | "POST" | "PATCH" | "DELETE" | "PUT";
  path: string;
  params: { path: Record<string, unknown>; query: Record<string, unknown>; header: Record<string, string> };
  contentType?: string;
  body?: unknown;
  success: number[];
  responseContentType: string | null;
}

const MOCK = process.env.TUBEBE_MOCK_URL;
const fixtures: Fixture[] = JSON.parse(readFileSync(new URL("../../contract/requests.json", import.meta.url), "utf8")).operations;
const skip = MOCK ? false : "TUBEBE_MOCK_URL is not set (point it at a Prism mock of contract/openapi.yaml)";

// A minimal OAuth 2.0 token endpoint: checks the client-credentials form and counts token requests.
let tokenRequests = 0;
const tokenServer = createServer((req, res) => {
  let body = "";
  req.on("data", (c) => (body += c));
  req.on("end", () => {
    const form = new URLSearchParams(body);
    const ok = req.method === "POST" && form.get("grant_type") === "client_credentials" && form.get("client_id") === "contract-test" && form.get("client_secret") === "not-a-secret";
    tokenRequests++;
    res.writeHead(ok ? 200 : 401, { "Content-Type": "application/json" });
    res.end(JSON.stringify(ok ? { access_token: "contract-test-token", token_type: "Bearer", expires_in: 300 } : { error: "invalid_client" }));
  });
});

let tubebe: Tubebe;
before(async () => {
  if (skip) return;
  await new Promise<void>((resolve) => tokenServer.listen(0, "127.0.0.1", resolve));
  const { port } = tokenServer.address() as AddressInfo;
  tubebe = new Tubebe({
    clientId: "contract-test",
    clientSecret: "not-a-secret",
    baseUrl: MOCK,
    tokenUrl: `http://127.0.0.1:${port}/token`,
    maxRetries: 0, // a mock answer is final
  });
});
after(() => {
  tokenServer.close();
});

// An 8x8 grey PNG.
const PNG = Uint8Array.from(
  Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAAAAADhZOFXAAAAEklEQVR4nGNoaGhgQAYMpAsAAN3EH4FTUpCZAAAAAElFTkSuQmCC", "base64"),
);

let exercised = 0;
test("every operation: request accepted by the contract mock, response parsed", { skip }, async (t) => {
  for (const op of fixtures) {
    await t.test(`${op.method} ${op.path} (${op.operationId})`, async () => {
      const init: Record<string, unknown> = { params: op.params };
      // Binary downloads: images (GET /files/{id}/content) and PDFs (certification evidence).
      if (op.responseContentType?.startsWith("image/") || op.responseContentType === "application/pdf") init.parseAs = "blob";
      // Text downloads: CSV (the connection usage export) and XML (an invoice's UBL 2.1 document).
      if (op.responseContentType?.startsWith("text/") || op.responseContentType === "application/xml") init.parseAs = "text";
      let result: { data: unknown; response: Response };
      try {
        if (op.contentType?.startsWith("image/")) {
          result = await tubebe.uploadFile(op.params.query.purpose as "delivery_photo", PNG, "image/png");
        } else {
          if (op.body !== undefined) init.body = op.body;
          if (op.contentType === "text/csv") {
            // A CSV body is sent as it is (openapi-fetch serialises JSON by default).
            init.headers = { "Content-Type": "text/csv" };
            init.bodySerializer = (b: unknown) => b;
          }
          const call = tubebe[op.method as "GET" | "POST" | "PUT" | "PATCH" | "DELETE"] as unknown as (p: string, i: object) => Promise<{ data: unknown; response: Response }>;
          result = await call(op.path, init);
        }
      } catch (err) {
        if (err instanceof ApiError) assert.fail(`${err.status}: ${JSON.stringify(err.body)}`);
        throw err;
      }
      const { data, response } = result;
      assert.ok(op.success.includes(response.status), `status ${response.status}, contract says ${op.success}`);
      // Prism lists what it found wrong in sl-violations. Request violations are the SDK's (they fail the test);
      // response violations are the mock's own (its generator ignores propertyNames and maxProperties) and are ignored.
      const violations = response.headers.get("sl-violations") ?? "";
      assert.ok(!violations.includes('"location":["request"'), `the mock rejected the request: ${violations.slice(0, 2000)}`);
      if (op.responseContentType === "application/json") {
        assert.equal(typeof data, "object");
        assert.notEqual(data, null);
        if (op.method === "GET" && op.operationId.startsWith("list")) {
          const page = data as { data: unknown; has_more: unknown };
          assert.ok(Array.isArray(page.data), "a list response has data[]");
          assert.equal(typeof page.has_more, "boolean");
        }
      } else if (op.responseContentType?.startsWith("image/") || op.responseContentType === "application/pdf") {
        assert.ok(data instanceof Blob, "binary content parsed as a Blob");
      } else if (op.responseContentType?.startsWith("text/") || op.responseContentType === "application/xml") {
        assert.equal(typeof data, "string", "text content parsed as a string");
      }
      exercised++;
    });
  }
  assert.equal(tokenRequests, 1, "one token for the whole run (cached)");
  console.log(`contract: ${exercised} of ${fixtures.length} operations exercised through the TypeScript SDK`);
  assert.equal(exercised, fixtures.length);
});

test("problem responses become ApiError with the parsed problem", { skip }, async () => {
  const err = await tubebe
    .GET("/orders/{order_id}", { params: { path: { order_id: "ord_01J9Z3K8Q4W7T2M5N6P8R0S1V3" } }, headers: { Prefer: "code=404" } })
    .then(() => undefined, (e: unknown) => e);
  assert.ok(err instanceof ApiError, "ApiError thrown");
  assert.equal(err.status, 404);
  assert.equal(typeof err.code, "string");
  assert.ok(err.problem, "problem parsed");
  assert.equal(err.response.headers.get("content-type")?.split(";")[0], "application/problem+json");
});
