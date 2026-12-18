# @tubebe/connect

The Tubebe connector SDK, for TypeScript on Node.js 24 or later. Use it to build a connector between an external
system (an ERP, WMS, POS, e-commerce store or carrier TMS) and Tubebe, on the public API only. Tubebe's own connectors
are built on it. Partners build theirs on it, and the hosted Connect runtime will run any adapter written to it. It
builds on [`@tubebe/sdk`](../typescript).

A connector runs only where the connector kit (`connector_kit_enabled`) is on for the organisation, and the runner
checks this on every pass. A Python edition (`tubebe-connect`) follows the same contract.

## Install

You need Node.js 24 or later. `@tubebe/sdk` is a peer dependency: npm installs it with this package.

```bash
npm install @tubebe/connect @tubebe/sdk
npx tubebe-connect init acme-erp --dir connectors/acme-erp --system-type erp
```

To build it from source, clone `https://github.com/tubebe-africa/tubebe-sdks`, build `typescript/` first
(`npm ci && npm run build`), then run `npm ci && npm pack` in `connect/`.

## What is in it

| Module | What it does |
|---|---|
| `adapter.ts` | **The adapter contract.** Every connector implements it: `connect`, `capabilities` and `health`; `handles` and `applyEvent` (Tubebe to the system); `pullKinds`, `pull` and `applyRecord` (the system to Tubebe). |
| `manifest.ts` | The capability manifest (`tubebe.connector/1`) that `capabilities()` returns, checked by the same rules as the API's connector catalogue (`GET /v1/connectors`). |
| `mapping/` | The mapping engine for `tubebe.mapping/1` templates, with the fixture runner. It is the same engine as the API's (`internal/connectkit/mapping`): the test suite runs the Go engine's fixtures, and both engines must give the same output, the same dropped fields and the same refusals. |
| `runtime.ts` | A connector's templates at run time. Each template loads only after its fixtures pass, and is found by exact version. A refusal becomes an integration exception. |
| `runner.ts` | One sync pass. It checks the gate, reads the `/events` log from its commit-safe cursor and pulls each source kind from its own cursor. Permanent problems become integration exceptions; transient ones are retried, then dead-lettered. It supports replay, and reports each sync with its duration (so Tubebe can measure latency and uptime). |
| `host.ts` | The Connect runtime's host. `ConnectHost` runs many connections in one process, each on its own schedule, woken early by a webhook, with jittered backoff after a failing pass; a contained or disabled connection stops. `ApiMessageLog` records every message and attempt on Tubebe (`/v1/integration-messages`). Tubebe then dead-letters on a final attempt and raises `connector_unavailable` itself, and replays requested on Tubebe run again. |
| `gateway.ts` | `@tubebe/sdk` with the connector rules. Every write carries `Tubebe-Connection` and a derived `Idempotency-Key`. A 404 on the connection stops the connector. Problems are classified as transient, stopping or permanent. |
| `idempotency.ts` | Keys of the form `<system>:<store>:<record>:<version>`, operation IDs and batch IDs. |
| `store.ts` | The durable state interface: cursors, events already applied, the write record (which outlives Tubebe's 24-hour replay window), the message log and the exceptions already reported. Two implementations: `MemoryStore` and `FileStore`. |
| `stock.ts` | Whether this connection may write an outlet's stock (`Location.stock_of_record`), and whether a balance is usable (never when it is stale). |
| `webhooks.ts` | A receiver that verifies deliveries, removes duplicates and wakes the runner. The `/events` log stays the source of truth. |
| `decimal.ts` | Exact decimals for quantities and money; nothing goes through a float. |

## The rules a connector keeps

- **Refuse by default.**
  - A populated field that no template declares is refused (`undeclared_field`).
  - A populated field a template declares unsupported is refused (`unsupported_field`), unless the message is allowed to be partial. Then it is left out and listed exactly in `dropped_fields`.
  - Compliance-critical values are never dropped, defaulted or invented: KRA PIN, VAT registration, eTIMS references, tax, currency, the credit-note link and reason, batch, expiry, serial, GTIN and quantities.
- **Nothing silent.** Every problem becomes an integration exception. It names the connection, the document by type and number, the stage, a catalogued code, whose fault it is, and the source system's own code.
- **Idempotent and resumable.** Tubebe events are applied once, by their ID, from the cursor. Source records are pulled by their change time. Every write carries a key derived from the record and the step, and is recorded durably.
- **Never matched by name.** Parties, products and locations are resolved by Tubebe ID, then by document number, then by GS1 keys.
- **Stock of record.** Stock is written only for outlets whose stock of record is this connection.
- **No secrets in files.** Credentials come from the environment.

## Start a connector

```bash
npx tubebe-connect init acme-erp --dir connectors/acme-erp --system-type erp
cd connectors/acme-erp && npm install && npm test
npx tubebe-connect test templates          # fixtures, coverage, certification
npx tubebe-connect manifest manifest.json  # the catalogue file for the release's pull request
```

The scaffold contains:
- the adapter, with the contract's methods;
- a draft manifest;
- one template with a fixture, so `test` passes straight away;
- a test.

Templates go in `templates/<system>/<object>/<in|out>/<version>/template.json`, with `fixtures/<case>.json` beside it.
`docs/integrations/MAPPING_ENGINE.md` gives the format.

## UBL 2.1 documents and partner profiles

Tubebe's own UBL 2.1 renderings (Order, OrderResponse, DespatchAdvice, ReceiptAdvice, Invoice, CreditNote) are
templates in `internal/connectkit/templates/ubl-2.1`. `api/mappings/ubl.md` ("Rendering inputs") gives the input of
each one. `renderUBL(template, result.output)` writes the XML; the Go renderer writes the same bytes.

```bash
npx tubebe-connect render ubl-2.1/Invoice/out/1.0.0/template.json invoice.json   # the XML, or every refusal
```

A connection's partner profile (`gateway.partnerProfile()`) holds what one trading relationship needs:
- code-list overrides;
- the partner's own numbers for parties, locations and products;
- unit and reason codes;
- splitting, formats and control-number sequences.

`engineProfile(profile.profile, template)` gives the mapping engine the overrides that template allows.
`gateway.controlNumbers(kind, count, {idempotencyKey})` allocates interchange, group or transaction numbers. They
come from Tubebe, so two instances of a connector never send the same one.

## Moving from `connectors/kit`

The local kit in `connectors/kit` was the stand-in for this package. Its names are kept:

| Kit | Here | Change |
|---|---|---|
| `errors.ts` | `errors.ts` | none (`DocumentType` added) |
| `idempotency.ts` | `idempotency.ts` | none (`cloudEventKey` added) |
| `store.ts` | `store.ts` | none |
| `tubebe.ts` (`TubebeGateway`) | `gateway.ts` | the same methods, plus `call()` for any other operation, `capabilities()`, `openingBalances()`, and `reportSync()` with the pass duration |
| `adapter.ts` | `adapter.ts` | `Capabilities` is now the manifest (`tubebe.connector/1`), as the catalogue stores it |
| `runner.ts` | `runner.ts` | it reports the pass duration with the sync |
| `stock.ts` | `stock.ts` | reads `Location.stock_of_record` only; the per-connection fallback configuration is gone now that the API carries it |
| `mapping.ts` (kit templates) | `mapping/` (`tubebe.mapping/1`) | templates convert field by field (see below) |

How the kit's template rules map to `tubebe.mapping/1`:

| Kit rule | `tubebe.mapping/1` |
|---|---|
| `{source, target, disposition}` | `{target, source, disposition, class}`: every field that writes output declares its data class |
| `excluded` | an `ignore` entry with its `reason` |
| `each` | an `each` group with its `fields` |
| `transform` | a `computed` field naming a registered hook, or a code list |
| `strict` | always strict |

A kit transform that reads the external system, such as a cross-reference lookup, does not become a hook: hooks are
deterministic and have no network access. Move it into the adapter. Resolve the value before mapping and pass it in
the input, or keep it in the partner profile's code lists.
