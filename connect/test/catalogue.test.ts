// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The connector SDK's manifest rules accept every manifest Tubebe has released (internal/connectkit/catalogue,
// Connect commercialisation B1) and refuse a hand-written status: the label and the certified states are Tubebe's.

import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";

import { validateManifest } from "../src/manifest.ts";

// The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform
// repository only; in the public SDK repository they are skipped.
const PLATFORM_ONLY = existsSync(join(import.meta.dirname, "..", "..", "..", "internal", "connectkit")) ? false : "needs the Tubebe platform repository's connector test data";

const DIR = join(import.meta.dirname, "..", "..", "..", "internal", "connectkit", "catalogue", "connectors");

function released(): [string, Record<string, unknown>][] {
  const out: [string, Record<string, unknown>][] = [];
  for (const c of readdirSync(DIR, { withFileTypes: true })) {
    if (!c.isDirectory()) continue;
    for (const f of readdirSync(join(DIR, c.name))) out.push([`${c.name}/${f}`, JSON.parse(readFileSync(join(DIR, c.name, f), "utf8"))]);
  }
  return out;
}

test("every released manifest passes the SDK's rules", { skip: PLATFORM_ONLY }, () => {
  const all = released();
  // Ten connectors; each release (1.0.0, 1.0.1, ...) keeps its own manifest file.
  assert.equal(new Set(all.map(([file]) => file.split("/")[0])).size, 10);
  assert.ok(all.length >= 10);
  for (const [file, m] of all) assert.deepEqual(validateManifest(m), [], file);
});

test("a manifest never sets its own label or a certified state", { skip: PLATFORM_ONLY }, () => {
  const [, m] = released()[0]!;
  const r = m["readiness"] as Record<string, unknown>;
  const codes = (x: unknown) => validateManifest(x).map((p) => p.code);
  assert.ok(codes({ ...m, readiness: { ...r, label: "Certified" } }).includes("computed_by_tubebe"));
  assert.ok(codes({ ...m, readiness: { ...r, state: "certified" } }).includes("derived_not_declared"));
  assert.ok(codes({ ...m, assurance: "certified" }).includes("must_be_tested_by_tubebe"));
  assert.ok(codes({ ...m, readiness: { ...r, state: "live_validated" } }).includes("needs_customer_system_run"));
});

test("scopes are resource:read or resource:write, sorted and unique (B4)", { skip: PLATFORM_ONLY }, () => {
  const [, m] = released()[0]!;
  const codes = (scopes: unknown) => validateManifest({ ...m, scopes }).map((p) => p.code);
  assert.deepEqual(codes(["events:read", "orders:write"]), []);
  assert.ok(codes(["orders:admin"]).includes("must_be_a_scope"));
  assert.ok(codes(["orders:write", "events:read"]).includes("must_be_sorted_and_unique"));
  assert.ok(codes(["events:read", "events:read"]).includes("must_be_sorted_and_unique"));
  assert.ok(codes("orders:read").includes("must_be_a_list"));
});
