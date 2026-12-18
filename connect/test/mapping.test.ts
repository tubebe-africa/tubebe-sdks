// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The mapping engine (tubebe.mapping/1). The conformance tests run the Go engine's fixture trees with this engine: the
// same template and input must give the same output, the same dropped fields and the same refusals in both runtimes.

import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

import { Decimal } from "../src/decimal.ts";
import { Engine, individualParties, RefusedError } from "../src/mapping/engine.ts";
import { passed, runDir } from "../src/mapping/fixtures.ts";
import { isCritical, tokens } from "../src/mapping/critical.ts";
import { localDate } from "../src/mapping/hooks.ts";
import { parseJSON, stringifyJSON } from "../src/mapping/json.ts";
import { InvalidTemplateError } from "../src/mapping/template.ts";

// The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform
// repository only; in the public SDK repository they are skipped.
const PLATFORM_ONLY = existsSync(join(import.meta.dirname, "..", "..", "..", "internal", "connectkit")) ? false : "needs the Tubebe platform repository's connector test data";

const here = dirname(fileURLToPath(import.meta.url));
const repo = join(here, "..", "..", "..");
/** The Go engine's own test templates and the connector templates: one tree of fixtures, two engines. */
const TREES = [
  join(repo, "internal", "connectkit", "mapping", "testdata", "templates"),
  join(repo, "internal", "connectkit", "templates"),
];

for (const root of TREES) {
  test(`conformance: every fixture under ${root.slice(repo.length + 1)} passes, as in the Go engine`, { skip: PLATFORM_ONLY }, () => {
    const reports = runDir(root);
    if (root.endsWith(join("connectkit", "templates"))) {
      // the connector lane adds templates here; the tree may still be empty
    } else assert.ok(reports.length > 0, "the Go engine's test templates are found");
    for (const r of reports) assert.ok(passed(r), `${r.dir}: ${r.failures.join("\n")}`);
  });
}

test("the order-response test template: coverage, data classes and certification as the Go engine reports them", { skip: PLATFORM_ONLY }, () => {
  const raw = readFileSync(join(TREES[0]!, "test", "order-response", "out", "1.0.0", "template.json"), "utf8");
  const t = new Engine().load(raw);
  assert.equal(t.ref, "test/order-response/out@1.0.0");
  const cov = t.coverage();
  assert.deepEqual(cov.unsupported, ["lines[].promised_delivery_date"]);
  assert.deepEqual(cov.ignored, ["order.id"]);
  assert.ok(cov.mapped.includes("order.number"));
  assert.equal(t.dataClasses().highest, "C2");
  assert.equal(t.certify().document, "order_response");
});

function load(fields: string, extra = "") {
  return new Engine().load(`{"format": "tubebe.mapping/1", "id": "test/x/out", "version": "1.0.0",
    "canonical": {"document": "order", "triggers": ["order.created"]}, "target": {"standard": "t", "document": "D"},
    ${extra} "fields": [${fields}]}`);
}

function codes(fn: () => unknown): string[] {
  try {
    fn();
  } catch (err) {
    if (err instanceof InvalidTemplateError) return err.problems.map((p) => p.code);
    if (err instanceof RefusedError) return err.refusals.map((r) => `${r.field}:${r.code}`);
    throw err;
  }
  return [];
}

test("loading refuses what the Go engine refuses", () => {
  assert.ok(codes(() => load(`{"target": "kra", "disposition": "defaulted", "default": "P000", "class": "C2"}`)).includes("compliance_critical_defaulted"));
  assert.ok(codes(() => load(`{"source": "tax_total", "disposition": "unsupported", "reason": "x"}`)).includes("compliance_critical_unsupported"));
  assert.ok(codes(() => load(`{"target": "a", "source": "a", "disposition": "mapped"}`)).includes("no_class"));
  assert.ok(codes(() => load(`{"target": "a", "source": "a", "disposition": "mapped", "class": "secret"}`)).includes("secret_outbound"));
  assert.ok(codes(() => load(`{"target": "a", "source": "a", "disposition": "mapped", "class": "C3"}`)).includes("personal_data_without_legal_basis"));
  assert.ok(codes(() => load(`{"target": "a", "source": "a", "disposition": "mapped", "class": "C1"}`, `"ignore": [{"path": "lines[].quantity", "reason": "x"}],`)).includes("compliance_critical_ignored"));
  assert.throws(() => load(`{"target": "a", "source": "a", "disposition": "mapped", "class": "C1", "colour": "red"}`), /unknown field/);
  assert.throws(() => new Engine().load(`{"format": "tubebe.mapping/1", "id": "test/x/out", "version": "1.0.0", "canonical": {"document": "payment", "triggers": ["payment.verified"]}, "target": {"standard": "t", "document": "D"}, "fields": [{"target": "a", "source": "a", "disposition": "mapped", "class": "C1"}]}`), (err) => err instanceof InvalidTemplateError && err.problems.some((p) => p.code === "unknown_canonical_document"));
});

test("refuse by default: unsupported, undeclared and critical values", () => {
  const t = load(`{"target": "n", "source": "number", "disposition": "mapped", "class": "C2"},
    {"target": "lines", "each": "lines", "fields": [
      {"target": "q", "source": "quantity", "disposition": "mapped", "class": "C2"},
      {"source": "note", "disposition": "unsupported", "reason": "no notes"}]}`);
  const e = new Engine();
  const input = `{"number": "PO-1", "lines": [{"quantity": "2.00", "note": "fragile"}], "colour": "red"}`;
  assert.deepEqual(codes(() => e.run(t, input)), ["colour:undeclared_field", "lines[0].note:unsupported_field"]);
  assert.deepEqual(codes(() => e.run(t, input, { allowPartial: true })), ["colour:undeclared_field"]);
  const ok = e.run(t, `{"number": "PO-1", "lines": [{"quantity": "2.00", "note": "fragile"}]}`, { allowPartial: true });
  assert.deepEqual(ok.dropped_fields, ["lines[0].note"]);
  // numbers and decimal strings are kept as written
  assert.equal(stringifyJSON(ok.output), `{"lines":[{"q":"2.00"}],"n":"PO-1"}`);
  const n = e.run(t, `{"number": "PO-1", "lines": [{"quantity": 2.50}]}`);
  assert.equal(stringifyJSON(n.output), `{"lines":[{"q":2.50}],"n":"PO-1"}`);
  // an undeclared critical value is refused as critical
  assert.throws(() => e.run(t, `{"number": "PO-1", "lines": [], "kra_pin": "P051234567X"}`), (err) => err instanceof RefusedError && err.refusals[0]!.critical === true);
});

// The Go engine's TestIndividualPartyConsent, case for case: a sole trader (its name is C3) is rendered only with the
// partner profile's consent flag for that party; refused when the flag is false and when it is absent.
test("a sole trader is rendered only with the partner profile's consent for that party", () => {
  const t = load(`{"target": "id", "source": "number", "disposition": "mapped", "class": "C2"},
    {"target": "buyer.name", "source": "buyer.legal_name", "disposition": "mapped", "class": "C2"},
    {"target": "buyer.pin", "source": "buyer.kra_pin", "disposition": "mapped", "class": "C2"},
    {"target": "buyer.tax_id", "source": "buyer_tax_id", "disposition": "mapped", "class": "C2"}`, `"ignore": [{"path": "buyer.id", "reason": "carried as a party"}],`);
  const e = new Engine();
  const buyer = "org_01JBUYR00000000000000000ZZ";
  const sole = `{"number": "1", "buyer": {"id": "${buyer}", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z", "is_individual": true}}`;
  const byPIN = `{"number": "1", "buyer": {"id": "${buyer}", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z"}}`;
  const byTaxID = `{"number": "1", "buyer_tax_id": "A000000000Z", "buyer": {"id": "${buyer}", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z"}}`;
  const consent = (v: boolean) => ({ individual_name_consent: { [buyer]: v } });
  for (const input of [sole, byPIN, byTaxID]) {
    const ok = e.run(t, input, { profile: consent(true) });
    assert.equal(stringifyJSON((ok.output as Record<string, unknown>)["buyer"] as never).includes(`"name":"A. Mwangi","pin":"A000000000Z"`), true);
    for (const profile of [consent(false), { individual_name_consent: { "org_01JOTHER0000000000000000ZZ": true } }, undefined]) {
      assert.deepEqual(codes(() => e.run(t, input, { profile, allowPartial: true, personalDataEnabled: true })), ["buyer:individual_party_not_consented"]);
    }
  }
  assert.deepEqual(codes(() => e.run(t, `{"number": "1", "buyer": {"legal_name": "A. Mwangi", "is_individual": true}}`, { profile: consent(true) })), ["buyer:individual_party_not_consented"]);
  assert.deepEqual(codes(() => e.run(t, `{"number": "1", "buyer": {"id": "${buyer}", "legal_name": "Duka Bora Limited", "kra_pin": "P000000000Z", "is_individual": false}}`)), []);
  const other = load(`{"target": "id", "source": "number", "disposition": "mapped", "class": "C2"}`, `"ignore": [{"path": "buyer", "reason": "not carried", "critical_reviewed": "the test document carries no party"}],`);
  assert.deepEqual(codes(() => e.run(other, sole)), []);
  const ps = individualParties(parseJSON(`{"seller_tax_id": "a000000000z", "seller": {"id": "org_x"}, "lines": [{"kra_pin": "P000000000Z"}]}`) as never);
  assert.deepEqual(ps.map((p) => [p.path, p.individual, p.id]), [["seller", true, "org_x"]]);
});

test("critical names and tokens", () => {
  assert.deepEqual(tokens("cbc:DocumentCurrencyCode"), ["document", "currency", "code"]);
  assert.deepEqual(tokens("VATNumber"), ["vat", "number"]);
  for (const name of ["kra_pin", "amount_tax", "product_uom_qty", "lines[].batch", "cbc:DocumentCurrencyCode", "SdcId"]) assert.ok(isCritical(name), name);
  for (const name of ["note", "customer", "lines[].description"]) assert.equal(isCritical(name), undefined, name);
});

test("decimals: exact, and rounded halves away from zero as Go's FloatString", () => {
  assert.equal(Decimal.of("2.345").toFixed(2), "2.35");
  assert.equal(Decimal.of("-2.345").toFixed(2), "-2.35");
  assert.equal(Decimal.of("-0.001").toFixed(2), "-0.00");
  assert.equal(Decimal.of("1e3").toFixed(0), "1000");
  assert.equal(Decimal.of("0.1").add(Decimal.of("0.2")).toString(), "0.3");
  assert.equal(Decimal.of("123456789012345678901234567890.5").toFixed(0), "123456789012345678901234567891");
  assert.equal(parseJSON(`{"a": 12345678901234567890.123}`) && stringifyJSON(parseJSON(`{"a": 12345678901234567890.123}`)), `{"a":12345678901234567890.123}`);
});

test("local_date: the date at the place, as the Go engine gives it", () => {
  const zone = (z: string) => ({ zone: z });
  assert.equal(localDate(["2026-11-08T22:30:00Z", "Africa/Nairobi"], {}), "2026-11-09");
  assert.equal(localDate(["2026-11-08T22:30:00Z"], zone("Africa/Nairobi")), "2026-11-09");
  assert.equal(localDate(["2026-11-08T22:30:00Z", null], zone("Europe/London")), "2026-11-08");
  assert.equal(localDate(["2026-11-09T01:00:00+03:00", "America/New_York"], zone("Africa/Nairobi")), "2026-11-08");
  assert.equal(localDate(["2026-11-08T23:59:59Z", "UTC"], {}), "2026-11-08");
  assert.equal(localDate([null, "Africa/Nairobi"], {}), undefined);
  for (const bad of [["2026-11-08T22:30:00Z"], ["2026-11-08T22:30:00Z", "Mars/Olympus"], ["2026-11-08T22:30:00Z", "Local"],
    ["2026-11-08", "Africa/Nairobi"], ["2026-11-08T22:30:00Z", "../../etc/passwd"]]) {
    assert.throws(() => localDate(bad, {}), Error, JSON.stringify(bad));
  }
});
