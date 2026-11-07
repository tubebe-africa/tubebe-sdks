// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
/**
 * Webhook verification and typed events. The vectors (contract/webhook-vectors.json) are made by the API's own
 * signer and envelope, so this verifier cannot drift from the server. The Python SDK runs the same vectors.
 */
import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { existsSync, readFileSync } from "node:fs";
import { test } from "node:test";

import {
  EVENT_SCHEMA_VERSIONS,
  EVENT_TYPES,
  TubebeError,
  WebhookVerificationError,
  isEvent,
  isEventType,
  parseEvent,
  parseSignatureHeader,
  verifyWebhook,
  type ParsedEvent,
  type Schemas,
  type TubebeEvent,
  type WebhookEvent,
} from "../src/index.ts";

interface Vector {
  name: string;
  body: string;
  header: string | null;
  secrets: string[];
  now: number;
  tolerance_seconds?: number;
  expect: string;
  event_type?: string;
}
const file = JSON.parse(readFileSync(new URL("../../contract/webhook-vectors.json", import.meta.url), "utf8")) as {
  default_tolerance_seconds: number;
  cases: Vector[];
};

test("the vectors cover every outcome", () => {
  const outcomes = new Set(file.cases.map((c) => c.expect));
  for (const o of ["valid", "missing_header", "malformed_header", "no_signature", "signature_mismatch", "timestamp_outside_tolerance", "invalid_event"]) {
    assert.ok(outcomes.has(o), o);
  }
  assert.equal(file.default_tolerance_seconds, 300);
});

for (const v of file.cases) {
  test(`vector: ${v.name}`, async () => {
    const raw = Buffer.from(v.body, "utf8");
    const options = { now: v.now, ...(v.tolerance_seconds === undefined ? {} : { toleranceSeconds: v.tolerance_seconds }) };
    // Raw bytes (a Buffer), an ArrayBuffer and the text all verify alike.
    for (const body of [raw, raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.byteLength), v.body]) {
      const run = verifyWebhook(body, v.header, v.secrets.length === 1 ? v.secrets[0]! : v.secrets, options);
      if (v.expect === "valid") {
        const event = await run;
        assert.equal(event.id, JSON.parse(v.body).id);
        if (v.event_type === "unknown") assert.equal(event.known, false);
        else assert.equal(event.type, v.event_type);
      } else {
        await assert.rejects(run, (err: unknown) => {
          assert.ok(err instanceof WebhookVerificationError, String(err));
          assert.ok(err instanceof TubebeError);
          assert.equal(err.code, v.expect);
          return true;
        });
      }
    }
  });
}

const signed = file.cases.find((c) => c.name === "one secret")!;

test("a valid order.accepted narrows to an Order", async () => {
  const event = await verifyWebhook(Buffer.from(signed.body, "utf8"), signed.header, signed.secrets, { now: signed.now });
  assert.ok(isEvent(event, "order.accepted"));
  const order: Schemas["Order"] = event.data.object;
  assert.equal(order.status, "accepted");
  assert.equal(order.lines[0]?.quantity.value, "10");
  assert.equal(order.acceptance_note, "Nairobi – Mombasa, 10 × crates ✓");
  assert.equal(event.tubebetradeid, "trd_01J9Z3K8Q4W7T2M5N6P8R0S1V4");
});

test("switch on type narrows data.object (type-checked by tsc)", () => {
  const describe = (event: ParsedEvent): string => {
    if (!event.known) return `newer than this SDK: ${event.type}`;
    switch (event.type) {
      case "order.accepted":
        return `order ${event.data.object.id} ${event.data.object.status}`;
      case "shipment.delivered":
        return `shipment ${event.data.object.id}`;
      default:
        return `other ${event.type}`;
    }
  };
  const e = parseEvent(Buffer.from(signed.body, "utf8"));
  assert.match(describe(e), /^order ord_.* accepted$/);
  // A known type, typed from the catalogue: TubebeEvent<"invoice.issued">["data"]["object"] is an Invoice.
  const invoice = (x: TubebeEvent<"invoice.issued">): Schemas["Invoice"] => x.data.object;
  assert.equal(typeof invoice, "function");
  // @ts-expect-error an Order is not a Shipment
  const wrong: Schemas["Shipment"] = (e as TubebeEvent<"order.accepted">).data.object;
  void wrong;
});

test("the default tolerance is 5 minutes, either way", async () => {
  const body = signed.body;
  const secret = signed.secrets[0]!;
  const t = 1_790_000_000;
  const header = (ts: number) => `t=${String(ts)},v1=${createHmac("sha256", secret).update(`${String(ts)}.${body}`).digest("hex")}`;
  await verifyWebhook(body, header(t), secret, { now: new Date((t + 300) * 1000) });
  await verifyWebhook(body, header(t), secret, { now: t - 300 });
  await assert.rejects(verifyWebhook(body, header(t), secret, { now: t + 301 }), { code: "timestamp_outside_tolerance" });
  // Without `now`, the real clock.
  const fresh = Math.floor(Date.now() / 1000);
  await verifyWebhook(body, header(fresh), secret);
  await assert.rejects(verifyWebhook(body, header(fresh - 3600), secret), { code: "timestamp_outside_tolerance" });
});

test("a signature is checked before the timestamp, and an error carries t", async () => {
  await assert.rejects(verifyWebhook(signed.body, signed.header, "whsec_other", { now: signed.now + 3600 }), (err: unknown) => {
    assert.ok(err instanceof WebhookVerificationError);
    assert.equal(err.code, "signature_mismatch");
    assert.equal(err.timestamp, Number(/t=(\d+)/.exec(signed.header!)![1]));
    return true;
  });
});

test("secrets are required", async () => {
  await assert.rejects(verifyWebhook(signed.body, signed.header, []), TypeError);
  await assert.rejects(verifyWebhook(signed.body, signed.header, ""), TypeError);
  await assert.rejects(verifyWebhook(signed.body, signed.header, "whsec_x", { toleranceSeconds: -1 }), TypeError);
});

test("parseSignatureHeader reads t and every v1", () => {
  assert.deepEqual(parseSignatureHeader("t=12,v1=aa, v1=bb,v2=cc"), { timestamp: 12, signatures: ["aa", "bb"] });
  assert.throws(() => parseSignatureHeader(undefined), { code: "missing_header" });
  assert.throws(() => parseSignatureHeader("t=-1,v1=aa"), { code: "malformed_header" });
});

test("parseEvent: unknown types and schema versions are UnknownEvent; non-events are refused", () => {
  const base = JSON.parse(signed.body) as { [k: string]: unknown };
  const unknownType = parseEvent({ ...base, type: "thing.happened" });
  assert.equal(unknownType.known, false);
  assert.equal(isEvent(unknownType, "order.accepted"), false);
  const newer = parseEvent({ ...base, tubebeschemaversion: "2" });
  assert.equal(newer.known, false);
  // An event stored before tubebeschemaversion existed is version 1.
  const { tubebeschemaversion: _v, ...old } = base;
  assert.ok(isEvent(parseEvent(old), "order.accepted"));
  for (const bad of ["not json", "[]", '{"specversion":"0.3","id":"x","type":"order.accepted","data":{"object":{}}}', '{"specversion":"1.0","id":"x","type":"order.accepted"}']) {
    assert.throws(() => parseEvent(bad), { code: "invalid_event" });
  }
  assert.throws(() => parseEvent(new Uint8Array([0xff, 0xfe])), { code: "invalid_event" });
});

// The event catalogue is in the platform repository only (sdk/typescript/test -> api/events); in the public SDK
// repository this check is skipped.
const CATALOGUE = new URL("../../../api/events/catalogue.yaml", import.meta.url);

test("the event types are the catalogue's", { skip: existsSync(CATALOGUE) ? false : "the event catalogue is in the platform repository only" }, () => {
  const catalogue = readFileSync(CATALOGUE, "utf8").split(/^planned:/m)[0]!;
  const entries = [...catalogue.matchAll(/^\s*-\s*\{?type:\s*([a-z_]+\.[a-z_]+)(.*)$/gm)];
  // public: false (the API exposure policy): the server emits it, the public SDK never names it. (One-line entries;
  // api/scripts/check_catalogue.py reads the YAML itself and checks the generated file too.)
  const hidden = entries.filter((m) => /\bpublic: false\b/.test(m[2]!)).map((m) => m[1]!);
  const types = entries.filter((m) => !/\bpublic: false\b/.test(m[2]!)).map((m) => m[1]);
  assert.ok(hidden.length > 0);
  assert.deepEqual([...EVENT_TYPES], types);
  for (const t of hidden) assert.equal(isEventType(t), false, t);
  for (const t of EVENT_TYPES) {
    assert.ok(isEventType(t));
    assert.ok(Number.isInteger(EVENT_SCHEMA_VERSIONS[t]) && EVENT_SCHEMA_VERSIONS[t] >= 1, t);
  }
  assert.equal(isEventType("order.shipped"), false);
  const all: WebhookEvent["type"][] = [...EVENT_TYPES];
  assert.equal(all.length, EVENT_TYPES.length);
});
