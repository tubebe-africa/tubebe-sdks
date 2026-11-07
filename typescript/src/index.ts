// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
export {
  ENVIRONMENTS,
  SDK_VERSION,
  Tubebe,
  etag,
  rateLimit,
  wasReplayed,
  type Environment,
  type ListItem,
  type ListPath,
  type Method,
  type RateLimit,
  type Result,
  type Schemas,
  type TubebeOptions,
} from "./client.ts";
export { ApiError, AuthenticationError, NetworkError, TubebeError, isApiError, type FieldError, type Problem } from "./errors.ts";
export { ClientCredentialsTokenSource, StaticTokenSource, type ClientCredentialsOptions } from "./auth.ts";
export {
  DEFAULT_RETRY,
  PERMANENT_PROBLEMS,
  TRANSIENT_PROBLEMS,
  createTransport,
  isRetryableRequest,
  isTransient,
  parseRetryAfter,
  type RetryOptions,
  type TokenSource,
  type TransportOptions,
} from "./transport.ts";
export {
  DEFAULT_TOLERANCE_SECONDS,
  EVENT_CATALOGUE_VERSION,
  EVENT_SCHEMA_VERSIONS,
  EVENT_TYPES,
  WebhookVerificationError,
  isEvent,
  isEventType,
  parseEvent,
  parseSignatureHeader,
  verifyWebhook,
  type EventData,
  type EventEnvelope,
  type EventObjects,
  type EventType,
  type ParsedEvent,
  type RawBody,
  type TubebeEvent,
  type UnknownEvent,
  type UntypedObject,
  type VerifyWebhookOptions,
  type WebhookErrorCode,
  type WebhookEvent,
} from "./webhooks.ts";
export type { components, operations, paths } from "./generated/schema.ts";
