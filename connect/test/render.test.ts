// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The UBL renderer: every UBL fixture of the template library renders, byte for byte, to the fixtures/<case>.xml the
// Go renderer writes (internal/connectkit/templates, TestUBLRenderings). Any difference is a bug in one of the two.

import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

import { Engine } from "../src/mapping/engine.ts";
import { isObject, parseJSON, stringifyJSON } from "../src/mapping/json.ts";
import { renderUBL, UBL_DOCUMENTS } from "../src/render/ubl.ts";

// The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform
// repository only; in the public SDK repository they are skipped.
const PLATFORM_ONLY = existsSync(join(import.meta.dirname, "..", "..", "..", "internal", "connectkit")) ? false : "needs the Tubebe platform repository's connector test data";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..", "..", "..", "internal", "connectkit", "templates", "ubl-2.1");

test("UBL renderings match the Go renderer byte for byte", { skip: PLATFORM_ONLY }, () => {
  const e = new Engine();
  let rendered = 0;
  for (const doc of UBL_DOCUMENTS) {
    const dir = join(root, doc, "out", "1.0.0");
    const t = e.load(readFileSync(join(dir, "template.json"), "utf8"));
    for (const f of readdirSync(join(dir, "fixtures")).filter((n) => n.endsWith(".json")).sort()) {
      const fx = parseJSON(readFileSync(join(dir, "fixtures", f), "utf8"));
      assert.ok(isObject(fx) && isObject(fx["expect"]));
      const golden = join(dir, "fixtures", f.replace(/\.json$/, ".xml"));
      if (!isObject(fx["expect"]) || !Object.prototype.hasOwnProperty.call(fx["expect"], "output")) {
        assert.equal(existsSync(golden), false, `${golden}: a refusal fixture has no rendering`);
        continue;
      }
      const o = isObject(fx["options"]) ? fx["options"] : {};
      const profile = isObject(o["profile"]) ? JSON.parse(stringifyJSON(o["profile"])) : undefined;
      const input = fx["input"];
      assert.ok(isObject(input));
      const res = e.run(t, input, { allowPartial: o["allow_partial"] === true, profile });
      const want = readFileSync(golden, "utf8").replaceAll("\r\n", "\n");
      assert.equal(renderUBL(t, res.output), want, `${doc}/${f}`);
      rendered++;
    }
  }
  assert.ok(rendered >= UBL_DOCUMENTS.length, `${rendered} renderings`);
});

test("the renderer refuses what it cannot write exactly", { skip: PLATFORM_ONLY }, () => {
  const e = new Engine();
  const t = e.load(readFileSync(join(root, "Invoice", "out", "1.0.0", "template.json"), "utf8"));
  assert.throws(() => renderUBL(t, { "cbc:Other": "x" }), /does not name/);
  assert.throws(() => renderUBL(t, { "cbc:ID": "a\u0001b" }), /XML can carry/);
  assert.throws(() => renderUBL(t, { "cac:InvoiceLine": [{ "cac:Item": { "cac:StandardItemIdentification": { "cbc:ID": { "@schemeID": "0160" } } } }] }), /qualifier/);
  const other = e.load(readFileSync(join(root, "Invoice", "out", "1.0.0", "template.json"), "utf8").replace('"standard": "ubl-2.1"', '"standard": "x12"'));
  assert.throws(() => renderUBL(other, {}), /not ubl-2.1/);
});

test("tubebe-connect render prints the XML, or every refusal", { skip: PLATFORM_ONLY }, async () => {
  const { main } = await import("../src/cli.ts");
  const { mkdtempSync, rmSync, writeFileSync } = await import("node:fs");
  const { tmpdir } = await import("node:os");
  const dir = mkdtempSync(join(tmpdir(), "tubebe-render-"));
  try {
    const base = join(root, "Order", "out", "1.0.0");
    const fx = JSON.parse(readFileSync(join(base, "fixtures", "order-local-date-two-lines.json"), "utf8")) as { input: Record<string, unknown> };
    writeFileSync(join(dir, "in.json"), JSON.stringify(fx.input));
    const out: string[] = [];
    assert.equal(main(["render", join(base, "template.json"), join(dir, "in.json")], (s) => out.push(s)), 0, out.join("\n"));
    assert.equal(out.join("\n") + "\n", readFileSync(join(base, "fixtures", "order-local-date-two-lines.xml"), "utf8").replaceAll("\r\n", "\n"));
    delete fx.input["time_zone"];
    writeFileSync(join(dir, "in.json"), JSON.stringify(fx.input));
    const refused: string[] = [];
    assert.equal(main(["render", join(base, "template.json"), join(dir, "in.json")], (s) => refused.push(s)), 1);
    assert.match(refused.join("\n"), /created_at: hook_failed/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("the partner profile applies to a template's overridable lists only, as the Go engine applies it", { skip: PLATFORM_ONLY }, async () => {
  const { engineProfile } = await import("../src/profile.ts");
  const e = new Engine();
  const load = (doc: string) => e.load(readFileSync(join(root, doc, "out", "1.0.0", "template.json"), "utf8"));
  const p = {
    code_lists: { "ubl-2.1/OrderResponse/out": { response_code: { conditionally_accepted: "4" } } },
    header_codes: { response_code: { accepted_in_full: "AK" } },
    reason_codes: { partial_stock: "R2" },
    unit_codes: { CT: "CS" },
  };
  assert.deepEqual(engineProfile(p, load("OrderResponse")), { code_lists: { response_code: { conditionally_accepted: "4" }, reason: { partial_stock: "R2" } } });
  assert.deepEqual(engineProfile(p, load("ReceiptAdvice")), { code_lists: { reason: { partial_stock: "R2" } } });
  assert.deepEqual(engineProfile(p, load("Invoice")), { code_lists: {} });
});
