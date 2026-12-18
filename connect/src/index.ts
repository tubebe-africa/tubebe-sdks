// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// @tubebe/connect: the Tubebe connector SDK. Build a connector on the public contract only: the adapter contract, the
// mapping engine (tubebe.mapping/1) and its fixture runner, the sync runner over the /events log and the source
// system's own cursors, idempotency keys that outlive Tubebe's 24-hour replay, the durable store interface, the stock
// of record check, webhooks that wake the runner, and the capability manifest (tubebe.connector/1).

export type { Adapter, AdapterIdentity, ApplyOutcome, Capabilities, InboundRecord, PullCursor, RunContext } from "./adapter.ts";
export { Decimal } from "./decimal.ts";
export {
  ConnectorStopped,
  IntegrationProblem,
  TransientProblem,
  problem,
  type DocumentType,
  type ExceptionCode,
  type ExceptionSource,
  type ExceptionStage,
  type ProblemDetail,
} from "./errors.ts";
export { TubebeGateway, classify, type Connection, type Delivery, type Invoice, type Location, type Order, type Product, type Schemas, type Shipment, type TubebeEvent, type WriteOptions } from "./gateway.ts";
export { batchId, cloudEventKey, idempotencyKey, operationId, sha256Hex } from "./idempotency.ts";
export { MANIFEST_FORMAT, FEATURES, manifestFile, validateManifest, type Manifest, type ManifestDocument, type ManifestProblem } from "./manifest.ts";
export { Engine, RefusedError, type Options as MappingOptions, type Profile, type Refusal, type Result as MappingResult } from "./mapping/engine.ts";
export { diffJSON, passed, runDir, type FixtureResult, type TemplateReport } from "./mapping/fixtures.ts";
export { builtins, Registry, type FieldHook, type PrepareHook } from "./mapping/hooks.ts";
export { JsonNumber, parseJSON, stringifyJSON, toJson, type Json, type JsonObject } from "./mapping/json.ts";
export { InvalidTemplateError, Template, FORMAT as MAPPING_FORMAT, type Certification, type Coverage, type DataClassReport } from "./mapping/template.ts";
export { isCritical } from "./mapping/critical.ts";
export { Runner, type RunOptions, type RunReport } from "./runner.ts";
export { MappingRuntime } from "./runtime.ts";
export { stockAuthority, usableBalance, type AuthorityDecision } from "./stock.ts";
export { FileStore, MemoryStore, emptyState, type MessageRecord, type MessageState, type State, type Store, type WriteRecord } from "./store.ts";
export { verifyWebhook, webhookReceiver, WebhookVerificationError, type ParsedEvent } from "./webhooks.ts";
export { ApiMessageLog, ConnectHost, type HostReport, type HostedConnection } from "./host.ts";
export type { MessageLog, MessageOutcome } from "./runner.ts";
export { renderUBL, ublOrder, UBL_DOCUMENTS, UBL_STANDARD } from "./render/ubl.ts";
export { engineProfile, type PartnerProfileContent } from "./profile.ts";
