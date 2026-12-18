// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The capability manifest, format tubebe.connector/1: what a connector version declares it does (the API's
// internal/connectkit/catalogue, served by GET /v1/connectors). An adapter returns its manifest from capabilities();
// `tubebe-connect manifest` writes it as the catalogue file <connector>/<version>.json for the release's pull request.
// validateManifest applies the same rules as the API's catalogue loader.

import type { DocumentType } from "./errors.ts";

export const MANIFEST_FORMAT = "tubebe.connector/1";

export const SYSTEM_TYPES = ["erp", "wms", "pos", "ecommerce", "tms", "other"] as const;
export const HOSTINGS = ["customer_installed", "tubebe_hosted", "edge_agent", "partner_hosted", "integration_platform"] as const;
export const ASSURANCES = ["tested_by_tubebe", "certified"] as const;
export const ENVIRONMENTS = ["sandbox", "production"] as const;
export const DOCUMENT_TYPES = ["order", "order_response", "despatch_advice", "receipt_advice", "invoice", "credit_note", "product",
  "offer", "stock", "shipment", "delivery", "other"] as const;
export const ROLES = ["supplier", "buyer", "carrier"] as const;
export const FEATURES = ["partial_acceptance", "partial_shipment", "backorders", "credit_notes", "lot_and_expiry", "serials",
  "kra_pin", "etims_references", "stock_snapshots", "stock_of_record_external", "price_lists", "units_of_measure"] as const;
export const FEATURE_VALUES = ["supported", "unsupported", "not_applicable"] as const;
/**
 * How far a version has been proven (optional block; every connector Tubebe publishes has it). A manifest declares only
 * these states, each with its evidence: certification_pending and certified come from Tubebe's certificate register,
 * never a manifest, and Tubebe writes the label.
 */
export const DECLARABLE_READINESS = ["contract_tested", "integration_tested", "vendor_sandbox_run", "live_validated", "retired"] as const;
export const DERIVED_READINESS = ["certification_pending", "certified"] as const;
export const EVIDENCE_KINDS = ["contract_tests", "ci_integration_run", "vendor_sandbox_run", "customer_system_run"] as const;
export const EVIDENCE_SCOPES = ["read_write", "read_only"] as const;
export const IMPLEMENTATIONS = ["self_service", "partner_assisted"] as const;
const STATE_EVIDENCE: Record<string, string> = {
  contract_tested: "contract_tests", integration_tested: "ci_integration_run", vendor_sandbox_run: "vendor_sandbox_run", live_validated: "customer_system_run",
};

export interface ManifestEvidence {
  kind: (typeof EVIDENCE_KINDS)[number];
  environment: string;
  scope: (typeof EVIDENCE_SCOPES)[number];
  result: string;
  ref: string;
  date: string;
}

export interface ManifestReadiness {
  state: (typeof DECLARABLE_READINESS)[number];
  /** The system's name as Tubebe's status label uses it ("Business Central"). */
  system: string;
  evidence: ManifestEvidence[];
}

export interface ManifestDocument {
  document: DocumentType;
  direction: "inbound" | "outbound";
  /** The mapping template and version: <system>/<object>/<in|out>@<semver>. */
  template: string;
  /** The Tubebe events that send an outbound document. */
  triggers: string[];
  roles: (typeof ROLES)[number][];
  description?: string;
}

export interface Manifest {
  format: typeof MANIFEST_FORMAT;
  connector: string;
  version: string;
  display_name: string;
  vendor: string;
  system_type: (typeof SYSTEM_TYPES)[number];
  description: string;
  hosting: (typeof HOSTINGS)[number];
  publisher: string;
  assurance: (typeof ASSURANCES)[number];
  environments: (typeof ENVIRONMENTS)[number][];
  released_at: string;
  deprecated_at: string | null;
  expires_at: string | null;
  successor: string | null;
  documents: ManifestDocument[];
  features: Partial<Record<(typeof FEATURES)[number], (typeof FEATURE_VALUES)[number]>>;
  refused: { what: string; reason: string }[];
  limits: Record<string, number | string>;
  docs_url: string | null;
  /** The API scopes the connector's machine client needs; its directory listing declares exactly these. */
  scopes?: string[];
  readiness?: ManifestReadiness;
  supported_versions?: string[];
  support?: { maintainer: string; boundary: string; implementation: (typeof IMPLEMENTATIONS)[number] };
  licence?: string;
  changes?: string;
}

export interface ManifestProblem {
  field: string;
  code: string;
  detail?: string;
}

const NAME = /^[a-z][a-z0-9-]{1,39}$/;
const SEMVER = /^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$/;
const TEMPLATE = /^[a-z0-9][a-z0-9.-]*\/[A-Za-z0-9._-]+\/(in|out)@(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$/;
const EVENT = /^[a-z][a-z_]*(\.[a-z][a-z_]*)+$/;
const LIMIT_KEY = /^[a-z][a-z0-9_]{0,63}$/;
const SCOPE = /^[a-z][a-z_]*:(read|write)$/;
const KEYS = new Set(["format", "connector", "version", "display_name", "vendor", "system_type", "description", "hosting", "publisher",
  "assurance", "environments", "released_at", "deprecated_at", "expires_at", "successor", "documents", "features", "refused", "limits", "docs_url",
  "scopes", "readiness", "supported_versions", "support", "licence", "changes"]);
/** The optional keys: written only when present. */
const OPTIONAL = new Set(["scopes", "readiness", "supported_versions", "support", "licence", "changes"]);
const DOC_KEYS = new Set(["document", "direction", "template", "triggers", "roles", "description"]);

function isDate(s: unknown): s is string {
  if (typeof s !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(`${s}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) === s;
}

/** The rules of the API's catalogue loader; an empty list is a valid manifest. */
export function validateManifest(m: unknown): ManifestProblem[] {
  const out: ManifestProblem[] = [];
  const add = (field: string, code: string, detail?: string) => out.push(detail ? { field, code, detail } : { field, code });
  if (typeof m !== "object" || m === null || Array.isArray(m)) return [{ field: "", code: "must_be_an_object" }];
  const o = m as Record<string, unknown>;
  for (const k of Object.keys(o)) if (!KEYS.has(k)) add(k, "unknown_field");
  const text = (field: string, max: number) => {
    const v = o[field];
    if (typeof v !== "string" || v.trim() === "" || v.length > max) add(field, `must_be_1_to_${max}_characters`);
  };
  const oneOf = (field: string, v: unknown, list: readonly string[]) => {
    if (typeof v !== "string" || !list.includes(v)) add(field, "unknown_value", list.join(", "));
  };
  if (o["format"] !== MANIFEST_FORMAT) add("format", `must_be_${MANIFEST_FORMAT}`);
  if (typeof o["connector"] !== "string" || !NAME.test(o["connector"])) add("connector", "must_be_a_lowercase_name");
  if (typeof o["version"] !== "string" || !SEMVER.test(o["version"])) add("version", "must_be_semver");
  text("display_name", 100);
  text("vendor", 100);
  text("description", 1000);
  text("publisher", 100);
  oneOf("system_type", o["system_type"], SYSTEM_TYPES);
  oneOf("hosting", o["hosting"], HOSTINGS);
  oneOf("assurance", o["assurance"], ASSURANCES);
  const envs = o["environments"];
  if (!Array.isArray(envs) || envs.length === 0) add("environments", "required");
  else envs.forEach((e, i) => oneOf(`environments[${i}]`, e, ENVIRONMENTS));
  if (!isDate(o["released_at"])) add("released_at", "must_be_a_date");
  const dep = o["deprecated_at"];
  const exp = o["expires_at"];
  if (dep != null && (!isDate(dep) || dep < String(o["released_at"]))) add("deprecated_at", "must_be_a_date_after_released_at");
  if (exp != null) {
    if (dep == null) add("expires_at", "needs_deprecated_at");
    else if (!isDate(exp)) add("expires_at", "must_be_a_date");
    else if (isDate(dep)) {
      const min = new Date(`${dep}T00:00:00Z`);
      min.setUTCMonth(min.getUTCMonth() + 12);
      if (exp < min.toISOString().slice(0, 10)) add("expires_at", "at_least_12_months_after_deprecated_at");
    }
  }
  const succ = o["successor"];
  if (succ != null && (typeof succ !== "string" || !SEMVER.test(succ) || succ === o["version"])) add("successor", "must_be_another_version");
  const docsUrl = o["docs_url"];
  if (docsUrl != null && (typeof docsUrl !== "string" || !docsUrl.startsWith("https://"))) add("docs_url", "must_be_https");
  const docs = o["documents"];
  if (!Array.isArray(docs) || docs.length === 0) add("documents", "required");
  else {
    const seen = new Set<string>();
    docs.forEach((d, i) => {
      const f = `documents[${i}].`;
      if (typeof d !== "object" || d === null) return add(`documents[${i}]`, "must_be_an_object");
      const x = d as Record<string, unknown>;
      for (const k of Object.keys(x)) if (!DOC_KEYS.has(k)) add(f + k, "unknown_field");
      oneOf(f + "document", x["document"], DOCUMENT_TYPES);
      oneOf(f + "direction", x["direction"], ["inbound", "outbound"]);
      const t = x["template"];
      if (typeof t !== "string" || !TEMPLATE.test(t)) add(f + "template", "must_be_a_template_reference", "<system>/<object>/<in|out>@<semver>");
      else {
        const dir = t.split("@")[0]!.split("/")[2];
        if ((dir === "in") !== (x["direction"] === "inbound")) add(f + "template", "must_match_direction");
        if (seen.has(t)) add(f + "template", "duplicate");
        seen.add(t);
      }
      const triggers = Array.isArray(x["triggers"]) ? x["triggers"] : [];
      triggers.forEach((e, j) => {
        if (typeof e !== "string" || !EVENT.test(e)) add(`${f}triggers[${j}]`, "must_be_an_event_type");
      });
      if (x["direction"] === "outbound" && triggers.length === 0) add(f + "triggers", "required_for_outbound");
      const roles = Array.isArray(x["roles"]) ? x["roles"] : [];
      if (roles.length === 0) add(f + "roles", "required");
      roles.forEach((r, j) => oneOf(`${f}roles[${j}]`, r, ROLES));
    });
  }
  const features = (o["features"] ?? {}) as Record<string, unknown>;
  for (const [k, v] of Object.entries(features)) {
    oneOf(`features.${k}`, k, FEATURES);
    oneOf(`features.${k}`, v, FEATURE_VALUES);
  }
  const refused = Array.isArray(o["refused"]) ? o["refused"] : [];
  refused.forEach((r, i) => {
    const x = (r ?? {}) as Record<string, unknown>;
    if (typeof x["what"] !== "string" || !x["what"].trim() || x["what"].length > 300) add(`refused[${i}].what`, "must_be_1_to_300_characters");
    if (typeof x["reason"] !== "string" || !x["reason"].trim() || x["reason"].length > 1000) add(`refused[${i}].reason`, "must_be_1_to_1000_characters");
  });
  for (const [k, v] of Object.entries((o["limits"] ?? {}) as Record<string, unknown>)) {
    if (!LIMIT_KEY.test(k)) add(`limits.${k}`, "must_be_a_snake_case_key");
    if (typeof v === "string" ? v === "" || v.length > 200 : typeof v !== "number") add(`limits.${k}`, "must_be_a_number_or_a_string");
  }
  const r = o["readiness"];
  if (r !== undefined && r !== null) {
    const x = r as Record<string, unknown>;
    for (const k of Object.keys(x)) if (!["state", "system", "evidence"].includes(k)) add(`readiness.${k}`, k === "label" ? "computed_by_tubebe" : "unknown_field");
    const state = x["state"];
    if (typeof state === "string" && (DERIVED_READINESS as readonly string[]).includes(state)) add("readiness.state", "derived_not_declared");
    else oneOf("readiness.state", state, DECLARABLE_READINESS);
    if (typeof x["system"] !== "string" || !x["system"].trim() || x["system"].length > 100) add("readiness.system", "must_be_1_to_100_characters");
    const ev = Array.isArray(x["evidence"]) ? (x["evidence"] as Record<string, unknown>[]) : [];
    ev.forEach((e, i) => {
      const f = `readiness.evidence[${i}].`;
      oneOf(f + "kind", e?.["kind"], EVIDENCE_KINDS);
      oneOf(f + "scope", e?.["scope"], EVIDENCE_SCOPES);
      for (const [k, n] of [["environment", 200], ["result", 200], ["ref", 300]] as const) {
        const v = e?.[k];
        if (typeof v !== "string" || !v.trim() || v.length > n) add(f + k, `must_be_1_to_${n}_characters`);
      }
      if (!isDate(e?.["date"])) add(f + "date", "must_be_a_date");
    });
    const need = typeof state === "string" ? STATE_EVIDENCE[state] : undefined;
    if (need && !ev.some((e) => e?.["kind"] === need)) add("readiness.evidence", `needs_${need}`);
    if (state === "retired" && dep == null) add("readiness.state", "retired_needs_deprecated_at");
    if (o["assurance"] !== "tested_by_tubebe") add("assurance", "must_be_tested_by_tubebe");
  }
  const sc = o["scopes"];
  if (sc !== undefined) {
    if (!Array.isArray(sc)) add("scopes", "must_be_a_list");
    else sc.forEach((s, i) => {
      if (typeof s !== "string" || !SCOPE.test(s)) add(`scopes[${i}]`, "must_be_a_scope");
      else if (i > 0 && s <= String(sc[i - 1])) add(`scopes[${i}]`, "must_be_sorted_and_unique");
    });
  }
  const sv = o["supported_versions"];
  if (sv !== undefined && (!Array.isArray(sv) || sv.some((v) => typeof v !== "string" || !v.trim() || v.length > 100))) add("supported_versions", "must_be_a_list_of_names");
  const sp = o["support"];
  if (sp !== undefined) {
    const x = (sp ?? {}) as Record<string, unknown>;
    if (typeof x["maintainer"] !== "string" || !x["maintainer"].trim() || x["maintainer"].length > 100) add("support.maintainer", "must_be_1_to_100_characters");
    if (typeof x["boundary"] !== "string" || !x["boundary"].trim() || x["boundary"].length > 1000) add("support.boundary", "must_be_1_to_1000_characters");
    oneOf("support.implementation", x["implementation"], IMPLEMENTATIONS);
  }
  if (o["licence"] !== undefined && (typeof o["licence"] !== "string" || o["licence"].length > 200)) add("licence", "too_long");
  if (o["changes"] !== undefined && (typeof o["changes"] !== "string" || o["changes"].length > 2000)) add("licence", "too_long");
  return out;
}

/** The manifest as the catalogue file: keys in a fixed order, two-space indentation, a final newline. */
export function manifestFile(m: Manifest): string {
  const ordered: Record<string, unknown> = {};
  const src = m as unknown as Record<string, unknown>;
  for (const k of KEYS) {
    if (OPTIONAL.has(k) && src[k] === undefined) continue;
    ordered[k] = src[k] ?? (k === "features" || k === "limits" ? {} : k === "refused" ? [] : null);
  }
  return `${JSON.stringify(ordered, null, 2)}\n`;
}
