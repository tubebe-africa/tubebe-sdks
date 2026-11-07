# tubebe: Python SDK for the Tubebe API

A typed client for `https://api.tubebe.africa/v1` and the sandbox, generated from the API's OpenAPI 3.1 contract
(`contract/openapi.yaml` in the [SDK repository](https://github.com/tubebe-africa/tubebe-sdks)). Every operation is a function and every schema an attrs model; sync and asyncio are both
supported. A thin hand-written layer adds:

- OAuth 2.0 client-credentials tokens from Tubebe ID, cached and refreshed;
- an `Idempotency-Key` on every POST, kept across retries;
- retries on 429 and 5xx that honour `Retry-After`, only for requests that are safe to repeat;
- cursor pagination;
- typed RFC 9457 problem errors;
- webhook signature verification and typed events (see [Webhooks](#webhooks)).

## Install

You need Python 3.11 or later.

```bash
pip install tubebe
```

Until the first release is on PyPI, install it from source as below. It is typed
(`py.typed`), so mypy and pyright check your calls against the contract.

### From source

```bash
git clone https://github.com/tubebe-africa/tubebe-sdks.git
pip install ./tubebe-sdks/python         # or: pip install -e "./tubebe-sdks/python[test]" for development
```

## Quickstart: first call in under 5 minutes

1. In the sandbox Tubebe workspace, create an API client. Note its **client ID** and **client secret**.
2. Run:

```python
import os
import tubebe
from tubebe.api.network import get_own_organization

tb = tubebe.connect(
    environment="sandbox",                       # the default; "production" needs production credentials
    client_id=os.environ["TUBEBE_CLIENT_ID"],
    client_secret=os.environ["TUBEBE_CLIENT_SECRET"],
)
org = get_own_organization.sync(client=tb)
print(org.id, org.legal_name)
```

`tubebe.from_env()` reads the same variables: `TUBEBE_CLIENT_ID`, `TUBEBE_CLIENT_SECRET` and `TUBEBE_ENVIRONMENT`.
It also reads `TUBEBE_VERSION`, `TUBEBE_BASE_URL` and `TUBEBE_TOKEN_URL`.

`examples/core_flow.py` runs the whole sandbox core flow with three clients (supplier, buyer, carrier): product,
offer, order, acceptance, shipment, dispatch, ePOD, invoice, trade and events.

## Calls

Each operation of the contract is a module, `tubebe.api.<tag>.<operation>`. The tags are `network`, `commerce`,
`movement`, `money`, `inventory`, `authenticity`, `usage` and `events`. Each module has four functions:

| Function | Returns |
|---|---|
| `sync()` | the model |
| `sync_detailed()` | a `Response` with `status_code`, `headers` and `parsed` |
| `asyncio()` | the model, for asyncio |
| `asyncio_detailed()` | a `Response`, for asyncio |

The arguments are:

- path parameters, positionally;
- `body=`, a model from `tubebe.models`;
- query and header parameters, as keywords (`tubebe_version`, `if_match`, `idempotency_key`, ...).

Enum values are plain strings (`status="accepted"`).

Any 4xx or 5xx raises (see [Errors](#errors)), so `sync()` returns the model. The type is `Model | None`, the
generator's convention, but `None` is never returned for a documented answer.

```python
from tubebe.api.commerce import accept_order, create_order
from tubebe.api.network import get_location, update_location
from tubebe.models import LocationUpdate, OrderCreate, OrderCreateLinesItem, Quantity

order = create_order.sync(client=tb, body=OrderCreate(
    supplier_id="org_…", currency="KES",
    lines=[OrderCreateLinesItem(line_id="1", product_id="prd_…", quantity=Quantity(value="10", unit="EA"))],
))
accept_order.sync(order.id, client=tb)

# Updates use optimistic concurrency: send back the ETag you read.
resp = get_location.sync_detailed(location_id, client=tb)
update_location.sync(location_id, client=tb, body=LocationUpdate(name="Main warehouse"), if_match=tubebe.etag(resp))
```

`connect()` also takes defaults for every call:

- `version="2026-10-01"` sends `Tubebe-Version`. Without it, the version pinned to the key applies.

The organisation a call acts for is always the one the credential is bound to (claim `tubebe_org`); there is no organisation header.

A per-call argument wins. For asyncio, use the same client: `async with tb: await list_orders.asyncio(client=tb)`.

## Authentication

- **Client credentials** (`client_id`, `client_secret`) is the method for a system integration. The SDK fetches a
  token from the environment's Tubebe ID token endpoint and refreshes it before it expires. If the API refuses a
  token, the SDK fetches a new one and repeats the call once. Sandbox and production credentials are separate and
  never interchangeable.
- **Which token endpoint.** In the sandbox the default is realm `tubebe-keys`, which issues the keys made in the
  developer console. A sandbox key Tubebe issued to you by invitation uses realm `tubebe`: pass
  `token_url="https://sandbox-auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token"` or set
  `TUBEBE_TOKEN_URL`.
- **Your own token**: `access_token="…"`, or a function that returns the current token. Use this for user tokens
  from the authorization-code flow with PKCE.
- **Some acts are people's only.** Whatever a key's token carries, an API key or machine client is refused with
  `403 person_required` when it registers or changes a payment destination (`POST /payment-destinations` and its
  `/versions`: where money goes is changed only by a person in the Workspace, with a fresh step-up; Tubebe API
  exposure policy, layer 2), shares data, or changes partner listings. Reading your destinations works with a key.
- Keep client secrets on a server, out of source code and apps.

If Tubebe ID refuses the credentials, the SDK raises `tubebe.AuthenticationError`. It carries the OAuth `error`, for
example `invalid_client`.

## Pagination

Lists use cursor pagination. Each page is `data`, `has_more` and `next_cursor`; `limit` is 1 to 100 (default 20).

```python
from tubebe.api.commerce import list_orders

for order in tubebe.paginate(list_orders.sync, client=tb, status="accepted", limit=100):
    print(order.id)

for page in tubebe.pages(list_orders.sync, client=tb):        # page by page
    ...

async for order in tubebe.apaginate(list_orders.asyncio, client=tb):
    ...
```

## Idempotency and retries

- **Idempotency-Key.** Every POST carries one: a UUID, unless you pass `idempotency_key=`. The same key is sent on
  every retry. For 24 hours, the API answers a repeated key with the stored response instead of applying the write
  twice. `tubebe.was_replayed(resp)` tells you when that happened (header `Idempotent-Replayed`); `resp` is a
  `*_detailed` result.
- **Your own key.** Pass one when one logical write may be submitted more than once. For example, derive it from
  your draft or message ID: `idempotency_key="draft-42"`.
- **What is retried.** Statuses 429, 500, 502, 503 and 504, and connection failures. Only requests that are safe to
  repeat are retried: GET, HEAD, OPTIONS, PUT and DELETE, plus POST, because it always has a key. PATCH is never
  retried.
- **Backoff.** Exponential with jitter: 0.5 s, 1 s, 2 s, up to 8 s. `Retry-After` is honoured. If `Retry-After` is
  over 60 s, the SDK does not wait: it raises the error, with `retry_after` set.
- **Tuning.** `max_retries=` (default 3), `retry=tubebe.RetryPolicy(...)` and `timeout=` (default 30 s per
  attempt).

## Response headers

The contract declares the headers the API sets. Read them from a `*_detailed` result:

- `tubebe.etag(resp)`: the object's version (`ETag`), for `if_match=` on the next update. Not sent on a replay.
- `tubebe.was_replayed(resp)`: `Idempotent-Replayed: true`.
- `tubebe.rate_limit(resp)`: a `tubebe.RateLimit` (`limit`, `remaining`, `reset`, `policy`) from the `RateLimit-*`
  headers on every authenticated response, or `None`. Pace bulk work with `remaining`.

## Errors

| Exception | When |
|---|---|
| `tubebe.ApiError` | The API answered 4xx or 5xx. See the fields below |
| `tubebe.AuthenticationError` | Tubebe ID refused the client credentials |
| `tubebe.NetworkError` | No HTTP response (DNS, TLS, reset, timeout) after the retries |

`ApiError` has these fields:

- `status`;
- `code`: stable, branch on it;
- `title` and `detail`;
- `errors`: the field errors of a 422 `validation_failed`;
- `request_id`: quote it to support;
- `retry_after`;
- `problem`: the parsed `Problem` model;
- `headers`.

All three exceptions are subclasses of `tubebe.TubebeError`.

```python
try:
    accept_order.sync(order_id, client=tb)
except tubebe.ApiError as e:
    if e.code == "order_not_accepting":
        ...                                  # already cancelled or accepted
    elif e.code == "validation_failed":
        print([(x.field, x.code) for x in e.errors])
    else:
        raise
```

The API may add enum values without a new version, so the models keep a value they do not know (for example a new
order `status`) as it is. Treat it as "something new", not as an error.

## Webhooks

Tubebe POSTs each event to your endpoint as a CloudEvent, signed in the `Tubebe-Signature` header.
`tubebe.verify_webhook` checks the signature over the raw body in constant time, refuses a timestamp more than 5
minutes from your clock, and returns the event as a typed class:

```python
import os

from flask import Flask, request

import tubebe
from tubebe.events import OrderAcceptedEvent, ShipmentDeliveredEvent

app = Flask(__name__)


@app.post("/tubebe/webhooks")
def tubebe_webhook():
    try:
        # The raw body, exactly as received: verify before any JSON parsing.
        event = tubebe.verify_webhook(
            request.get_data(), request.headers.get("Tubebe-Signature"), os.environ["TUBEBE_WEBHOOK_SECRET"]
        )
    except tubebe.WebhookVerificationError as e:
        return e.code, 400
    match event:  # answer within 10 seconds; queue the work and deduplicate on event.id
        case OrderAcceptedEvent():
            print(event.data.object.status, event.data.object.acceptance_note)  # a tubebe.models.Order
        case ShipmentDeliveredEvent():
            print(event.data.object.id)  # a tubebe.models.Shipment
        case tubebe.UnknownEvent():
            pass  # a type or schema version this SDK does not know yet
    return "", 204
```

- **Secret rotation.** For 24 hours after `rotate-secret`, Tubebe signs with the new and the old secret (two `v1`
  values). Pass the secret you hold, or both while you switch over: `verify_webhook(body, header, [new, old])`. Any
  match is accepted.
- **Options.** `tolerance=` (seconds, default 300) and `now=` (Unix seconds, for tests).
- **Errors.** `tubebe.WebhookVerificationError` (a `TubebeError`) with a stable `code`: `missing_header`,
  `malformed_header`, `no_signature`, `signature_mismatch`, `timestamp_outside_tolerance` or `invalid_event` (signed,
  but not a CloudEvent, or `data.object` does not match the type's schema). The signature is checked before the
  timestamp.
- **Typed events.** `tubebe.events` has one frozen dataclass per type of the event catalogue
  (`api/events/catalogue.yaml`): `OrderAcceptedEvent`, `InvoiceIssuedEvent` and so on. `event.data.object` is the
  type's model from `tubebe.models`; `tubebe.events.WebhookEvent` is their union. Narrow with `match` or
  `isinstance`. `event.raw` is the event as received.
- **Unknown events.** A type added after your SDK version, or a `tubebeschemaversion` it does not describe, comes back
  as `tubebe.UnknownEvent`, with `data.object` a dict. Ignore it or update the SDK; never fail on it.
- **Events from `GET /events`.** `tubebe.parse_event(item)` gives the same typed event without verifying anything.

The helpers are tested against vectors made by the API's own signer (`contract/webhook-vectors.json` in the SDK
repository).

## Files

```python
photo = tubebe.upload_file(client=tb, content=jpeg_bytes, content_type="image/jpeg", purpose="delivery_photo")
# cite photo.id in POST /deliveries: ProofOfDelivery(photo_file_ids=[photo.id], ...)
```

Use `tubebe.upload_file` rather than `tubebe.api.movement.upload_file`: the generated function always labels the body
`image/png`.

## Development

`tubebe/api/`, `tubebe/models/`, `client.py`, `errors.py`, `types.py` and `events.py` are generated from the
contract and the event catalogue by Tubebe for each release: never edit them; propose a change in an issue. In this
directory:

```bash
pip install -e ".[test]"
mypy && mypy tests examples   # strict type checks
pytest -q                     # unit and webhook tests; the contract tests run when TUBEBE_MOCK_URL points at a mock
```

The generator is [openapi-python-client](https://github.com/openapi-generators/openapi-python-client) 0.29.1, with
its enum checks made tolerant of new values. See `CONTRIBUTING.md` in the repository root before opening a pull
request.

## Versions, changes and licence

- **Versions** follow Semantic Versioning and the API contract: `MAJOR.MINOR` is the contract version the SDK was
  generated from (`info.version`), and the patch number is the SDK's own.
  `tubebe.__version__` is sent in the `User-Agent`.
- **Changes** are in `CHANGELOG.md`, shipped in the sdist (Keep a Changelog).
- **Licence**: the Apache License 2.0 (`LICENSE`, `NOTICE`; third-party notices in `THIRD_PARTY_NOTICES`). Only this
  client code is licensed this way: the Tubebe platform and API service are proprietary, and your use of the API is
  governed by the terms of your API access. The licence grants no right to use Tubebe's names or marks.
