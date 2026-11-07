# @tubebe/sdk: TypeScript SDK for the Tubebe API

Typed client for `https://api.tubebe.africa/v1` and the sandbox, generated from the API's OpenAPI 3.1 contract
(`contract/openapi.yaml` in the [SDK repository](https://github.com/tubebe-africa/tubebe-sdks)). Every path, parameter, body and response is typed from the contract. A thin hand-written
layer adds what every integration needs:

- OAuth 2.0 client-credentials tokens from Tubebe ID, cached and refreshed;
- an `Idempotency-Key` on every POST, kept across retries;
- retries on 429 and 5xx (honouring `Retry-After`) for requests that are safe to repeat;
- cursor pagination;
- typed RFC 9457 problem errors;
- webhook signature verification and typed events (see [Webhooks](#webhooks)).

## Install

You need Node.js 20.3 or later (22.18 or later to run the TypeScript examples directly).

```bash
npm install @tubebe/sdk
```

Until the first release is on npm, install it from source as below. The package
is ESM only and ships its own type declarations.

### From source

```bash
git clone https://github.com/tubebe-africa/tubebe-sdks.git
cd tubebe-sdks/typescript
npm ci
npm pack                      # builds dist/ and writes tubebe-sdk-0.2.0.tgz
cd /path/to/your/app
npm install /path/to/tubebe-sdks/typescript/tubebe-sdk-0.2.0.tgz
```

## Quickstart: your first call in under 5 minutes

1. In the Tubebe workspace (sandbox), create an API client. Note its **client ID** and **client secret**.
2. Run:

```ts
import { Tubebe } from "@tubebe/sdk";

const tubebe = new Tubebe({
  environment: "sandbox", // the default; "production" needs production credentials
  clientId: process.env.TUBEBE_CLIENT_ID,
  clientSecret: process.env.TUBEBE_CLIENT_SECRET,
});

const { data: org } = await tubebe.GET("/organizations/me");
console.log(org.id, org.legal_name);
```

```bash
TUBEBE_CLIENT_ID=... TUBEBE_CLIENT_SECRET=... node first-call.mjs
```

`Tubebe.fromEnv()` reads the same variables: `TUBEBE_CLIENT_ID`, `TUBEBE_CLIENT_SECRET` and `TUBEBE_ENVIRONMENT`.
It also reads `TUBEBE_VERSION`, `TUBEBE_BASE_URL` and `TUBEBE_TOKEN_URL` when they are set.

`examples/core-flow.ts` runs the whole sandbox core flow: product, offer, order, acceptance, shipment, dispatch,
ePOD, invoice, trade and events. It uses three clients: supplier, buyer and carrier.

## Calls

`GET`, `POST`, `PATCH` and `DELETE` take a path exactly as the contract writes it, plus its parameters and body. Every
call returns `{ data, response }`:

- `data` is typed from the contract.
- `response` is the fetch `Response`, for headers.

Any 4xx or 5xx throws (see [Errors](#errors)).

```ts
const { data: order } = await tubebe.POST("/orders", {
  body: { supplier_id: "org_…", currency: "KES", lines: [{ line_id: "1", product_id: "prd_…", quantity: { value: "10", unit: "EA" } }] },
});
await tubebe.POST("/orders/{order_id}/accept", { params: { path: { order_id: order.id } } });

// Updates use optimistic concurrency: send back the ETag you read.
const { data: loc, response } = await tubebe.GET("/locations/{location_id}", { params: { path: { location_id } } });
await tubebe.PATCH("/locations/{location_id}", {
  params: { path: { location_id }, header: { "If-Match": response.headers.get("ETag")! } },
  body: { name: "Main warehouse" },
});
```

Schema types are available as `Schemas["Order"]`, `Schemas["Shipment"]` and so on.

`tubebe.raw` is the underlying [openapi-fetch](https://openapi-ts.dev/openapi-fetch/) client. It shares the same
authentication, idempotency and retries, but returns `{ data, error, response }` instead of throwing.

Defaults for every call:

- `version: "2026-10-01"` sends `Tubebe-Version`. Without it, the version pinned to your key applies.

The organisation a call acts for is always the one the credential is bound to (claim `tubebe_org`); there is no organisation header.

A value set on a single call wins over the default.

## Authentication

- **Client credentials** (`clientId`, `clientSecret`): a system integration. The SDK fetches a token from the
  environment's Tubebe ID token endpoint and refreshes it before it expires. If the API refuses a token, the SDK
  gets a new one and repeats the call once. Sandbox and production credentials are separate and never
  interchangeable.
- **Which token endpoint.** In the sandbox the default is realm `tubebe-keys`, which issues the keys made in the
  developer console. A sandbox key Tubebe issued to you by invitation uses realm `tubebe`: pass
  `tokenUrl: "https://sandbox-auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token"` or set
  `TUBEBE_TOKEN_URL`.
- **Your own token** (`accessToken: "…"`, or a function that returns the current token): use this for user tokens
  from the authorization-code flow with PKCE.
- **Some acts are people's only.** Whatever a key's token carries, an API key or machine client is refused with
  `403 person_required` when it registers or changes a payment destination (`POST /payment-destinations` and its
  `/versions`: where money goes is changed only by a person in the Workspace, with a fresh step-up; Tubebe API
  exposure policy, layer 2), shares data, or changes partner listings. Reading your destinations works with a key.
- Keep client secrets on a server. Never put them in a browser, a mobile app or source code.

The token endpoint refusing the credentials throws `AuthenticationError`, with the OAuth `error` code (for example
`invalid_client`).

## Pagination

Lists use cursor pagination. A page is `{ data, has_more, next_cursor }`, and `limit` is 1 to 100 (default 20).

```ts
for await (const order of tubebe.paginate("/orders", { params: { query: { status: "accepted", limit: 100 } } })) {
  console.log(order.id);
}
for await (const page of tubebe.pages("/events", { params: { query: { trade_id } } })) { /* page.data */ }
```

## Idempotency and retries

- Every POST carries an `Idempotency-Key`. The SDK generates a UUID unless you pass your own key, and sends the same
  key on every retry. Within 24 hours, the API replays the stored response for a repeated key instead of applying
  the write twice. `wasReplayed(response)` tells you when that happened (header `Idempotent-Replayed`).
- Pass your own key when one logical write may be submitted more than once, for example a key derived from your
  draft or message ID: `params: { header: { "Idempotency-Key": "draft-42" } }`.
- Retries cover:
  - status 429, 500, 502, 503 and 504;
  - connection failures.

  They apply only to requests that are safe to repeat: GET, HEAD, OPTIONS, PUT, DELETE, and POST (which always has
  a key). PATCH is never retried.
- Backoff is exponential with jitter: 0.5 s, then 1 s, then 2 s, up to 8 s. `Retry-After` is honoured. A
  `Retry-After` longer than 60 s is not waited for: the error is thrown, with `retryAfter` set.
- `maxRetries` (default 3), `retry: { baseDelayMs, maxDelayMs, maxRetryAfterMs }` and `timeoutMs` (default
  30 000 per attempt) tune this behaviour.

## Response headers

The contract declares the headers the API sets, and the generated types include them. Read them from `response`:

- `etag(response)`: the object's version (`ETag`), for `If-Match` on the next PATCH. Not sent on a replay.
- `wasReplayed(response)`: `Idempotent-Replayed: true`.
- `rateLimit(response)`: `{ limit, remaining, reset, policy }` from the `RateLimit-*` headers, on every authenticated
  response. Pace bulk work with `remaining`.

## Errors

| Error | When |
|---|---|
| `ApiError` | The API answered 4xx or 5xx. Fields: `status`, `code` (stable: branch on it), `title`, `detail`, `errors` (field errors of a 422 `validation_failed`), `requestId` (quote it to support), `retryAfter`, `problem`, `response` |
| `AuthenticationError` | Tubebe ID refused the client credentials |
| `NetworkError` | No HTTP response (DNS, TLS, reset, timeout) after the retries |

All three extend `TubebeError`.

```ts
import { isApiError } from "@tubebe/sdk";
try {
  await tubebe.POST("/orders/{order_id}/accept", { params: { path: { order_id } } });
} catch (err) {
  if (isApiError(err, "order_not_accepting")) { /* already cancelled or accepted */ }
  else if (isApiError(err, "validation_failed")) console.log(err.errors);
  else throw err;
}
```

Enums may gain values without a new API version. Treat an unknown `status` as "something new", not as an error.

## Webhooks

Tubebe POSTs each event to your endpoint as a CloudEvent, signed in the `Tubebe-Signature` header.
`verifyWebhook` checks the signature over the raw body in constant time, refuses a timestamp more than 5 minutes from
your clock, and returns the event, typed from the contract:

```ts
import express from "express";
import { WebhookVerificationError, verifyWebhook } from "@tubebe/sdk";

const app = express();
// The raw body, exactly as received: verify before any JSON parsing.
app.post("/tubebe/webhooks", express.raw({ type: "application/cloudevents+json" }), async (req, res) => {
  let event;
  try {
    event = await verifyWebhook(req.body, req.get("Tubebe-Signature"), process.env.TUBEBE_WEBHOOK_SECRET!);
  } catch (err) {
    if (err instanceof WebhookVerificationError) return res.status(400).send(err.code);
    throw err;
  }
  res.sendStatus(204); // answer within 10 seconds, then do the work (deduplicate on event.id)
  if (!event.known) return; // a type or schema version newer than this SDK
  switch (event.type) {
    case "order.accepted":
      console.log(event.data.object.status, event.data.object.acceptance_note); // an Order
      break;
    case "shipment.delivered":
      console.log(event.data.object.id); // a Shipment
      break;
  }
});
```

- **Secret rotation.** For 24 hours after `POST /webhook-endpoints/{id}/rotate-secret`, Tubebe signs with the new
  and the old secret (two `v1` values). Pass the secret you hold, or both while you switch over:
  `verifyWebhook(body, header, [newSecret, oldSecret])`. Any match is accepted.
- **Options.** `{ toleranceSeconds }` (default 300) and `{ now }` (a `Date` or Unix seconds, for tests).
- **Errors.** `WebhookVerificationError` (a `TubebeError`) with a stable `code`: `missing_header`,
  `malformed_header`, `no_signature`, `signature_mismatch`, `timestamp_outside_tolerance` or `invalid_event` (signed,
  but not a CloudEvent). The signature is checked before the timestamp.
- **Typed events.** `WebhookEvent` is a union of every type in the event catalogue (`api/events/catalogue.yaml`).
  Once `event.known` is checked, `switch (event.type)` narrows `event.data.object` to the type's schema
  (`Schemas["Order"]` for `order.accepted`). `TubebeEvent<"invoice.issued">` names one type;
  `isEvent(event, "order.accepted")` narrows in an `if`. `EVENT_TYPES` lists them all.
- **Unknown events.** A type added after your SDK version, or a `tubebeschemaversion` it does not describe, comes back
  as an `UnknownEvent` with `known: false` and an untyped `data.object`. Ignore it or update the SDK; never fail on it.
  `known` is added by the SDK; it is not part of the CloudEvent.
- **Events from `GET /events`.** `parseEvent(item)` gives the same typed event without verifying anything.

Web Crypto only: the helpers run in Node.js, Deno, Bun and edge runtimes. They are tested against vectors made by the
API's own signer (`contract/webhook-vectors.json` in the SDK repository).

## Files

```ts
const { data: photo } = await tubebe.uploadFile("delivery_photo", jpegBytes, "image/jpeg");
// cite photo.id in POST /deliveries: proof.photo_file_ids
const { data: blob } = await tubebe.GET("/files/{file_id}/content", { params: { path: { file_id } }, parseAs: "blob" });
```

## Development

The code under `src/generated/` is generated from the contract (`schema.ts`) and the event catalogue (`events.ts`)
by Tubebe for each release: never edit it; propose a change in an issue. In this directory:

```bash
npm ci
npm run typecheck      # tsc --noEmit
npm test               # unit and webhook tests; the contract tests run when TUBEBE_MOCK_URL points at a mock
npm run build          # dist/
```

The generator is [openapi-typescript](https://openapi-ts.dev) 7.13.0, pinned in `package-lock.json`. The runtime is
openapi-fetch 0.17.0. See `CONTRIBUTING.md` in the repository root before opening a pull request.

## Versions, changes and licence

- **Versions** follow Semantic Versioning and the API contract: `MAJOR.MINOR` is the contract version the SDK was
  generated from (`info.version`), and the patch number is the SDK's own. `SDK_VERSION` is sent in the
  `User-Agent`.
- **Changes** are in `CHANGELOG.md`, shipped in the package (Keep a Changelog).
- **Licence**: the Apache License 2.0 (`LICENSE`, `NOTICE`; third-party notices in `THIRD_PARTY_NOTICES`). Only this
  client code is licensed this way: the Tubebe platform and API service are proprietary, and your use of the API is
  governed by the terms of your API access. The licence grants no right to use Tubebe's names or marks.
