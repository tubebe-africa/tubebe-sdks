// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Webhook signature verification and typed events. The signing scheme is the API's (the developer portal's
// Events page):
//
//   Tubebe-Signature: t=<unix seconds>,v1=<hex HMAC-SHA256(secret, "<t>.<raw body>")>[,v1=<the same with the previous secret>]
//
// For 24 hours after a secret rotation the header carries two v1 values (new, then old). The event types come from
// the generated catalogue (src/generated/events.ts). Web Crypto only, so it runs in Node.js, Deno, Bun, Cloudflare
// Workers and other edge runtimes alike.
import { TubebeError } from "./errors.ts";
import type { components } from "./generated/schema.ts";
import { EVENT_SCHEMA_VERSIONS, EVENT_TYPES, type EventObjects, type EventType } from "./generated/events.ts";

export { EVENT_CATALOGUE_VERSION, EVENT_SCHEMA_VERSIONS, EVENT_TYPES, type EventObjects, type EventType, type UntypedObject } from "./generated/events.ts";

/** How far `t` may be from the receiver's clock, either way: 5 minutes, as the API requires. */
export const DEFAULT_TOLERANCE_SECONDS = 300;

/** The CloudEvent envelope's attributes, apart from `type` and `data`. */
export type EventEnvelope = Omit<components["schemas"]["Event"], "type" | "data">;

/** `data` of an event: the object after the change, with what changed and, for physical movements, an EPCIS event. */
export type EventData<O> = {
  object: O;
  previous_attributes?: { [key: string]: unknown };
  epcis?: { [key: string]: unknown };
};

/**
 * An event of one type, with `data.object` typed from the contract. `known` (true) is added by the SDK; it is not
 * part of the CloudEvent.
 */
export type TubebeEvent<T extends EventType> = EventEnvelope & { type: T; known: true; data: EventData<EventObjects[T]> };

/** Any event type of the catalogue: a union on `type`, so `switch (event.type)` narrows `data.object`. */
export type WebhookEvent = { [T in EventType]: TubebeEvent<T> }[EventType];

/**
 * An event this SDK does not know: a type added after it was generated, or a `tubebeschemaversion` it does not
 * describe. `known` is false; `data.object` is untyped. Ignore it, or update the SDK; never fail on it.
 */
export type UnknownEvent = EventEnvelope & { type: string; known: false; data: EventData<{ [key: string]: unknown }> };

/**
 * What `parseEvent` and `verifyWebhook` return. Check `known` first, then switch on `type`:
 *
 *   if (!event.known) return; // newer than this SDK
 *   switch (event.type) { case "order.accepted": event.data.object.status; ... }
 */
export type ParsedEvent = WebhookEvent | UnknownEvent;

/** Why a delivery was refused. Stable: branch on it. */
export type WebhookErrorCode =
  | "missing_header" //               no Tubebe-Signature header
  | "malformed_header" //             no single integer t
  | "no_signature" //                 no v1 value
  | "signature_mismatch" //           no v1 value matches any secret (wrong secret, or the body or t was changed)
  | "timestamp_outside_tolerance" //  t is further from the receiver's clock than the tolerance
  | "invalid_event"; //               signed, but not a CloudEvent (parseEvent)

/** A webhook delivery that must not be trusted. Answer it with a 4xx (Tubebe retries) and log `code`. */
export class WebhookVerificationError extends TubebeError {
  readonly code: WebhookErrorCode;
  /** The header's `t`, when it had one. */
  readonly timestamp: number | undefined;

  constructor(code: WebhookErrorCode, message: string, timestamp?: number) {
    super(message);
    this.name = "WebhookVerificationError";
    this.code = code;
    this.timestamp = timestamp;
  }
}

export type VerifyWebhookOptions = {
  /** Seconds `t` may be from now, either way. Default 300 (5 minutes). */
  toleranceSeconds?: number;
  /** The receiver's clock, for tests: a `Date`, or Unix seconds. Default: now. */
  now?: Date | number;
};

/** A raw request body: the bytes exactly as received (a Node.js `Buffer` is a `Uint8Array`), or their UTF-8 text. */
export type RawBody = string | Uint8Array | ArrayBuffer;

const encoder = new TextEncoder();
const decoder = new TextDecoder("utf-8", { fatal: true });

function bytesOf(body: RawBody): Uint8Array {
  if (typeof body === "string") return encoder.encode(body);
  return body instanceof Uint8Array ? body : new Uint8Array(body);
}

function hexBytes(s: string): Uint8Array | undefined {
  if (s.length !== 64 || !/^[0-9a-fA-F]+$/.test(s)) return undefined;
  const out = new Uint8Array(32);
  for (let i = 0; i < 32; i++) out[i] = Number.parseInt(s.slice(2 * i, 2 * i + 2), 16);
  return out;
}

/** Compares two equal-length byte strings without stopping at the first difference. */
function constantTimeEqual(a: Uint8Array, b: Uint8Array): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a[i]! ^ b[i]!;
  return diff === 0;
}

async function hmacSha256(secret: string, message: Uint8Array<ArrayBuffer>): Promise<Uint8Array> {
  const key = await crypto.subtle.importKey("raw", encoder.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return new Uint8Array(await crypto.subtle.sign("HMAC", key, message));
}

/** The parts of a Tubebe-Signature header. Unknown keys (a future scheme) are ignored. */
export function parseSignatureHeader(header: string | null | undefined): { timestamp: number; signatures: string[] } {
  if (header === undefined || header === null || header.trim() === "") {
    throw new WebhookVerificationError("missing_header", "No Tubebe-Signature header: this is not a signed Tubebe delivery.");
  }
  const ts: string[] = [];
  const signatures: string[] = [];
  for (const part of header.split(",")) {
    const i = part.indexOf("=");
    if (i < 0) continue;
    const key = part.slice(0, i).trim();
    const value = part.slice(i + 1).trim();
    if (key === "t") ts.push(value);
    else if (key === "v1") signatures.push(value);
  }
  if (ts.length !== 1 || !/^\d{1,12}$/.test(ts[0]!)) {
    throw new WebhookVerificationError("malformed_header", "The Tubebe-Signature header has no single Unix-seconds timestamp (t=).");
  }
  const timestamp = Number(ts[0]);
  if (signatures.length === 0) {
    throw new WebhookVerificationError("no_signature", "The Tubebe-Signature header has no v1 signature.", timestamp);
  }
  return { timestamp, signatures };
}

/**
 * Verifies a webhook delivery and returns its event.
 *
 * - `rawBody`: the request body exactly as received, before any JSON parsing (with Express, `express.raw()`).
 * - `header`: the `Tubebe-Signature` header.
 * - `secrets`: the endpoint's signing secret (`whsec_…`), or several. The delivery is accepted when any `v1` value
 *   matches any secret, so a rotation needs no code change: for 24 hours Tubebe signs with the new and the old
 *   secret, and you may pass both while you switch over.
 *
 * Compares in constant time and refuses a `t` more than `toleranceSeconds` (default 300) from now. Throws
 * `WebhookVerificationError` (branch on `code`); never returns an unverified event. Deduplicate on `event.id`:
 * delivery is at least once.
 */
export async function verifyWebhook(
  rawBody: RawBody,
  header: string | null | undefined,
  secrets: string | readonly string[],
  options: VerifyWebhookOptions = {},
): Promise<ParsedEvent> {
  const keys = typeof secrets === "string" ? [secrets] : [...secrets];
  if (keys.length === 0 || keys.some((s) => typeof s !== "string" || s === "")) {
    throw new TypeError("verifyWebhook: pass the endpoint's signing secret (whsec_…), or several during a rotation");
  }
  const tolerance = options.toleranceSeconds ?? DEFAULT_TOLERANCE_SECONDS;
  if (!Number.isFinite(tolerance) || tolerance < 0) throw new TypeError("verifyWebhook: toleranceSeconds must be 0 or more");
  const { timestamp, signatures } = parseSignatureHeader(header);
  const body = bytesOf(rawBody);
  const prefix = encoder.encode(`${String(timestamp)}.`);
  const signed = new Uint8Array(prefix.length + body.length);
  signed.set(prefix);
  signed.set(body, prefix.length);
  const given = signatures.map(hexBytes).filter((s): s is Uint8Array => s !== undefined);
  let match = false;
  for (const secret of keys) {
    const expected = await hmacSha256(secret, signed);
    // Every value is compared, whatever matched before.
    for (const sig of given) match = constantTimeEqual(expected, sig) || match;
  }
  if (!match) {
    throw new WebhookVerificationError(
      "signature_mismatch",
      "No v1 signature matches the secret: check it is this endpoint's secret, and verify the raw body as received.",
      timestamp,
    );
  }
  const now = options.now === undefined ? Date.now() / 1000 : options.now instanceof Date ? options.now.getTime() / 1000 : options.now;
  if (Math.abs(Math.floor(now) - timestamp) > tolerance) {
    throw new WebhookVerificationError(
      "timestamp_outside_tolerance",
      `The delivery was signed at ${String(timestamp)}, more than ${String(tolerance)} s from this clock: a replay, or a clock out of sync (use NTP).`,
      timestamp,
    );
  }
  return parseEvent(body);
}

const knownTypes: ReadonlySet<string> = new Set(EVENT_TYPES);

/** True when `type` is an event type of the catalogue this SDK was generated from. */
export function isEventType(type: string): type is EventType {
  return knownTypes.has(type);
}

/**
 * Parses a CloudEvent (a verified webhook body, or an item of `GET /events`) into a typed event. It does not verify
 * anything: use `verifyWebhook` for deliveries. A type or `tubebeschemaversion` this SDK does not know gives an
 * `UnknownEvent` (`known: false`). Throws `WebhookVerificationError` with code `invalid_event` when the body is not a
 * CloudEvent.
 */
export function parseEvent(body: RawBody | object): ParsedEvent {
  let value: unknown = body;
  if (typeof body === "string" || body instanceof Uint8Array || body instanceof ArrayBuffer) {
    try {
      value = JSON.parse(typeof body === "string" ? body : decoder.decode(bytesOf(body)));
    } catch {
      throw new WebhookVerificationError("invalid_event", "The body is not JSON (UTF-8).");
    }
  }
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new WebhookVerificationError("invalid_event", "The body is not a CloudEvent (a JSON object).");
  }
  const e = value as { [key: string]: unknown };
  if (e.specversion !== "1.0" || typeof e.id !== "string" || typeof e.type !== "string") {
    throw new WebhookVerificationError("invalid_event", "The body is not a CloudEvent 1.0 (specversion, id, type).");
  }
  const isObject = (x: unknown) => typeof x === "object" && x !== null && !Array.isArray(x);
  if (!isObject(e.data) || !isObject((e.data as { object?: unknown }).object)) {
    throw new WebhookVerificationError("invalid_event", "The event has no data.object.");
  }
  // An event stored before 2026-10 has no tubebeschemaversion: it is version 1.
  const version = Number(typeof e.tubebeschemaversion === "string" ? e.tubebeschemaversion : "1");
  const known = isEventType(e.type) && EVENT_SCHEMA_VERSIONS[e.type] === version;
  return { ...e, known } as unknown as ParsedEvent;
}

/** Narrows an event to one type: `if (isEvent(event, "order.accepted")) event.data.object.lines`. */
export function isEvent<T extends EventType>(event: ParsedEvent, type: T): event is Extract<WebhookEvent, { type: T }> {
  return event.known && event.type === type;
}
