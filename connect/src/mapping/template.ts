// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Mapping templates, format tubebe.mapping/1 (the Go engine's template.go; the format is in
// docs/integrations/MAPPING_ENGINE.md). The same template file loads, validates and reports identically here and in
// the API, and gives the same output for the same input (the conformance test runs the Go engine's fixtures).

import { CERTIFICATION_CRITICAL, carries, criticalSegs, isCritical } from "./critical.ts";
import type { Registry } from "./hooks.ts";
import { isObject, JsonNumber, type Json, type JsonObject } from "./json.ts";
import { concat, eachOf, normString, parsePath, type PathExpr, type Seg } from "./path.ts";

export const FORMAT = "tubebe.mapping/1";

/** The canonical documents a template may map. Payments and remittances are refused until remittance allocation exists. */
const CANONICAL_DOCUMENTS = new Set(["order", "order_response", "despatch_advice", "shipment_status", "receipt_advice", "invoice",
  "credit_note", "inventory_report", "catalogue", "product", "party", "location"]);
const EVENT_TYPE = /^[a-z][a-z_]*(?:\.[a-z][a-z_]*)+$/;
const SYSTEM = /^[a-z0-9]+(?:[.-][a-z0-9]+)*$/;
const OBJECT = /^[A-Za-z0-9]+(?:[._-][A-Za-z0-9]+)*$/;
const SEMVER = /^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-((?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*))*))?$/;
const CLASSES = ["C0", "C1", "C2", "C3", "C4", "secret"] as const;
export type DataClass = (typeof CLASSES)[number];

export function classRank(c: string): number {
  const i = ["C0", "C1", "C2", "C3", "C4"].indexOf(c);
  return i < 0 ? 5 : i;
}

export type Disposition = "mapped" | "defaulted" | "computed" | "unsupported";

export interface Name {
  system: string;
  object: string;
  direction: "in" | "out";
}

export function parseName(s: string): Name {
  const parts = s.split("/");
  if (parts.length !== 3) throw new Error(`template name ${JSON.stringify(s)} is not <system>/<object>/<direction>`);
  const [system, object, direction] = parts as [string, string, string];
  if (system.length > 64 || !SYSTEM.test(system)) throw new Error(`template name ${JSON.stringify(s)}: the system ${JSON.stringify(system)} is not lower-case letters and digits separated by . or -`);
  if (object.length > 64 || !OBJECT.test(object)) throw new Error(`template name ${JSON.stringify(s)}: the object ${JSON.stringify(object)} is not letters and digits separated by ., _ or -`);
  if (direction !== "in" && direction !== "out") throw new Error(`template name ${JSON.stringify(s)}: the direction is ${JSON.stringify(direction)}, not in or out`);
  return { system, object, direction };
}

export function isSemver(s: string): boolean {
  return SEMVER.test(s);
}

export interface Field {
  target?: string;
  disposition?: string;
  source?: string;
  default?: Json;
  code_list?: string;
  hook?: string;
  inputs?: string[];
  args?: JsonObject;
  class?: string;
  required?: boolean;
  reason?: string;
  canonical?: string;
  each?: string;
  fields?: Field[];
}

export interface CompiledField extends Field {
  _target?: PathExpr;
  _source?: PathExpr;
  _each?: PathExpr;
  _inputs: PathExpr[];
  _fields?: CompiledField[];
}

export interface CodeList {
  description?: string;
  overridable?: boolean;
  entries: Record<string, string>;
}

export interface Coverage {
  mapped: string[];
  defaulted: string[];
  computed: string[];
  unsupported: string[];
  ignored: string[];
  targets_without_source: string[];
  critical_reviewed: string[];
  not_certifiable?: string;
}

export interface DataClassReport {
  highest: string;
  personal: string[];
  legal_basis?: string;
}

export interface Certification {
  document: string;
  certifiable: boolean;
  missing: string[];
  review: string[];
  note?: string;
}

export interface Problem {
  code: string;
  field: string;
  detail: string;
}

export class InvalidTemplateError extends Error {
  readonly template: string;
  readonly problems: Problem[];
  constructor(template: string, problems: Problem[]) {
    super(`template ${template} is invalid:${problems.map((p) => `\n  ${p.field}: ${p.detail} (${p.code})`).join("")}`);
    this.name = "InvalidTemplateError";
    this.template = template;
    this.problems = problems;
  }
}

const NO_CRITICAL_LIST = "no compliance-critical field list for this canonical document yet; it cannot be certified until one is added";

/** A loaded, validated template. */
export class Template {
  readonly format: string;
  readonly id: string;
  readonly version: string;
  readonly title: string | undefined;
  readonly canonical: { document: string; triggers: string[] };
  readonly target: { standard: string; document: string; version?: string; profile?: string };
  readonly legalBasis: string;
  readonly documentNumber: string;
  readonly deprecation: { deprecated_on: string; expires_on: string } | undefined;
  readonly prepare: { hook: string; args: JsonObject }[];
  readonly codeLists: Record<string, CodeList>;
  readonly name: Name;
  /** @internal */ readonly fields: CompiledField[];
  /** @internal */ readonly ignores: { pattern: Seg[]; reviewed: boolean }[];
  /** @internal */ readonly unsupported: { pattern: Seg[]; reason: string }[];
  readonly #coverage: Coverage;
  readonly #classes: DataClassReport;

  /** @internal */
  constructor(raw: Raw, name: Name, fields: CompiledField[], ignores: Template["ignores"], unsup: Template["unsupported"], coverage: Coverage, classes: DataClassReport) {
    this.format = raw.format;
    this.id = raw.id;
    this.version = raw.version;
    this.title = raw.title;
    this.canonical = { document: raw.canonical.document, triggers: raw.canonical.triggers ?? [] };
    this.target = raw.target;
    this.legalBasis = raw.legal_basis ?? "";
    this.documentNumber = raw.document_number ?? "";
    this.deprecation = raw.deprecation;
    this.prepare = (raw.prepare ?? []).map((s) => ({ hook: s.hook, args: s.args ?? {} }));
    this.codeLists = raw.code_lists ?? {};
    this.name = name;
    this.fields = fields;
    this.ignores = ignores;
    this.unsupported = unsup;
    this.#coverage = coverage;
    this.#classes = classes;
  }

  /** name@version */
  get ref(): string {
    return `${this.id}@${this.version}`;
  }

  coverage(): Coverage {
    const c = structuredClone(this.#coverage);
    if (!CERTIFICATION_CRITICAL[this.canonical.document]) c.not_certifiable = NO_CRITICAL_LIST;
    return c;
  }

  dataClasses(): DataClassReport {
    return structuredClone(this.#classes);
  }

  certify(): Certification {
    const c: Certification = { document: this.canonical.document, certifiable: false, missing: [], review: [...this.#coverage.critical_reviewed] };
    const required = CERTIFICATION_CRITICAL[this.canonical.document];
    if (!required) {
      c.note = NO_CRITICAL_LIST;
      return c;
    }
    const carried = [...this.#coverage.mapped, ...this.#coverage.defaulted, ...this.#coverage.computed];
    for (const r of required) if (!carried.some((h) => carries(h, r))) c.missing.push(r);
    c.certifiable = c.missing.length === 0;
    if (c.review.length > 0) c.note = "reviewed ignore entries over compliance-critical fields need the certifier's review";
    return c;
  }
}

// ------------------------------------------------------------------------------------------- decoding

/** The template as written. */
export interface Raw {
  format: string;
  id: string;
  version: string;
  title?: string;
  canonical: { document: string; triggers?: string[] };
  target: { standard: string; document: string; version?: string; profile?: string };
  legal_basis?: string;
  document_number?: string;
  deprecation?: { deprecated_on: string; expires_on: string };
  prepare?: { hook: string; args?: JsonObject }[];
  code_lists?: Record<string, CodeList>;
  ignore?: { path: string; reason: string; critical_reviewed?: string }[];
  fields: Field[];
}

type Shape = Record<string, "string" | "bool" | "object" | "any" | "strings" | ((v: Json, at: string) => unknown)>;

/** Decodes a JSON object strictly, as Go's DisallowUnknownFields does: unknown keys and wrong types are refused. */
function strict<T>(v: Json | undefined, at: string, shape: Shape): T {
  if (!isObject(v)) throw new Error(`${at || "template"}: want an object`);
  const out: Record<string, unknown> = {};
  for (const [k, x] of Object.entries(v)) {
    const kind = shape[k];
    const here = at ? `${at}.${k}` : k;
    if (!kind) throw new Error(`json: unknown field ${JSON.stringify(k)} at ${at || "template"}`);
    if (x === null) continue; // null is absent, as in Go for these fields
    if (typeof kind === "function") out[k] = kind(x, here);
    else if (kind === "string") {
      if (typeof x !== "string") throw new Error(`${here}: want a string`);
      out[k] = x;
    } else if (kind === "bool") {
      if (typeof x !== "boolean") throw new Error(`${here}: want true or false`);
      out[k] = x;
    } else if (kind === "object") {
      if (!isObject(x)) throw new Error(`${here}: want an object`);
      out[k] = x;
    } else if (kind === "strings") {
      if (!Array.isArray(x) || x.some((e) => typeof e !== "string")) throw new Error(`${here}: want an array of strings`);
      out[k] = x;
    } else out[k] = x;
  }
  return out as T;
}

function decodeField(v: Json, at: string): Field {
  return strict<Field>(v, at, {
    target: "string", disposition: "string", source: "string", default: "any", code_list: "string", hook: "string",
    inputs: "strings", args: "object", class: "string", required: "bool", reason: "string", canonical: "string", each: "string",
    fields: (x, here) => {
      if (!Array.isArray(x)) throw new Error(`${here}: want an array`);
      return x.map((e, i) => decodeField(e, `${here}[${i}]`));
    },
  });
}

export function decodeTemplate(v: Json): Raw {
  return strict<Raw>(v, "", {
    format: "string", id: "string", version: "string", title: "string", legal_basis: "string", document_number: "string",
    canonical: (x, at) => strict(x, at, { document: "string", triggers: "strings" }),
    target: (x, at) => strict(x, at, { standard: "string", document: "string", version: "string", profile: "string" }),
    deprecation: (x, at) => strict(x, at, { deprecated_on: "string", expires_on: "string" }),
    prepare: (x, at) => {
      if (!Array.isArray(x)) throw new Error(`${at}: want an array`);
      return x.map((e, i) => strict(e, `${at}[${i}]`, { hook: "string", args: "object" }));
    },
    code_lists: (x, at) => {
      if (!isObject(x)) throw new Error(`${at}: want an object`);
      return Object.fromEntries(Object.entries(x).map(([n, cl]) => [n, strict<CodeList>(cl, `${at}.${n}`, {
        description: "string", overridable: "bool",
        entries: (e, here) => {
          if (!isObject(e) || Object.values(e).some((s) => typeof s !== "string")) throw new Error(`${here}: want an object of strings`);
          return e;
        },
      })]));
    },
    ignore: (x, at) => {
      if (!Array.isArray(x)) throw new Error(`${at}: want an array`);
      return x.map((e, i) => strict(e, `${at}[${i}]`, { path: "string", reason: "string", critical_reviewed: "string" }));
    },
    fields: (x, at) => {
      if (!Array.isArray(x)) throw new Error(`${at}: want an array`);
      return x.map((e, i) => decodeField(e, `${at}[${i}]`));
    },
  });
}

// ------------------------------------------------------------------------------------------- loading

function validDate(s: string): Date | undefined {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return undefined;
  const d = new Date(`${s}T00:00:00Z`);
  return Number.isNaN(d.getTime()) || d.toISOString().slice(0, 10) !== s ? undefined : d;
}

class Loader {
  problems: Problem[] = [];
  coverage: Coverage = { mapped: [], defaulted: [], computed: [], unsupported: [], ignored: [], targets_without_source: [], critical_reviewed: [] };
  classes: DataClassReport = { highest: "", personal: [] };
  ignores: Template["ignores"] = [];
  unsup: Template["unsupported"] = [];
  name: Name = { system: "", object: "", direction: "in" };
  raw: Raw;
  hooks: Registry;

  constructor(raw: Raw, hooks: Registry) {
    this.raw = raw;
    this.hooks = hooks;
  }

  add(code: string, field: string, detail: string): void {
    this.problems.push({ code, field, detail });
  }

  header(): void {
    const t = this.raw;
    if (t.format !== FORMAT) this.add("unknown_format", "format", `format is ${JSON.stringify(t.format ?? "")}, not ${JSON.stringify(FORMAT)}`);
    try {
      this.name = parseName(t.id ?? "");
    } catch (err) {
      this.add("invalid_id", "id", (err as Error).message);
    }
    if (!SEMVER.test(t.version ?? "")) this.add("invalid_version", "version", `version ${JSON.stringify(t.version ?? "")} is not a semantic version (major.minor.patch, optional -pre-release)`);
    const doc = t.canonical?.document ?? "";
    if (!CANONICAL_DOCUMENTS.has(doc)) this.add("unknown_canonical_document", "canonical.document", `${JSON.stringify(doc)} is not a canonical document`);
    const triggers = t.canonical?.triggers ?? [];
    triggers.forEach((e, i) => {
      if (!EVENT_TYPE.test(e)) this.add("invalid_trigger", `canonical.triggers[${i}]`, `${JSON.stringify(e)} is not an event type`);
    });
    if (this.name.direction === "out" && this.name.system !== "" && triggers.length === 0) this.add("no_trigger", "canonical.triggers", "an outbound template names the events that trigger it");
    if (this.name.direction === "in" && this.name.system !== "" && triggers.length > 0) this.add("trigger_inbound", "canonical.triggers", "an inbound template is triggered by the message it maps, not by events");
    if (!t.target?.standard?.trim() || !t.target?.document?.trim()) this.add("no_target", "target", "the target names its standard or system and its document");
    const d = t.deprecation;
    if (d) {
      const from = validDate(d.deprecated_on ?? "");
      const until = validDate(d.expires_on ?? "");
      if (!from || !until) this.add("invalid_deprecation", "deprecation", "deprecated_on and expires_on are dates, YYYY-MM-DD");
      else {
        const min = new Date(from);
        min.setUTCFullYear(min.getUTCFullYear() + 1);
        if (until < min) this.add("short_deprecation", "deprecation.expires_on", "a version expires at least 12 months after its deprecation notice");
      }
    }
    if (t.document_number) {
      try {
        parsePath(t.document_number, "plain");
      } catch (err) {
        this.add("invalid_path", "document_number", (err as Error).message);
      }
    }
    (t.prepare ?? []).forEach((s, i) => {
      if (!this.hooks.prepare.has(s.hook)) this.add("unknown_hook", `prepare[${i}].hook`, `${JSON.stringify(s.hook)} is not a registered prepare hook`);
    });
  }

  codeLists(): void {
    for (const n of Object.keys(this.raw.code_lists ?? {}).sort()) {
      if (Object.keys(this.raw.code_lists![n]!.entries ?? {}).length === 0) this.add("empty_code_list", `code_lists.${n}`, "a code list has at least one entry");
    }
  }

  ignoreEntries(): void {
    (this.raw.ignore ?? []).forEach((ig, i) => {
      const f = `ignore[${i}]`;
      let x: PathExpr;
      try {
        x = parsePath(ig.path ?? "", "pattern");
      } catch (err) {
        this.add("invalid_path", `${f}.path`, (err as Error).message);
        return;
      }
      if (!(ig.reason ?? "").trim()) this.add("no_reason", `${f}.reason`, "an ignore entry says why its values are not carried");
      const reviewed = (ig.critical_reviewed ?? "").trim() !== "";
      const c = criticalSegs(x.segs);
      if (c && !reviewed) this.add("compliance_critical_ignored", `${f}.path`, `${ig.path} is compliance-critical (${c}) and is never ignored without critical_reviewed`);
      if (reviewed) this.coverage.critical_reviewed.push(`${normString(x.segs)}: ${ig.critical_reviewed}`);
      this.ignores.push({ pattern: x.segs, reviewed });
      this.coverage.ignored.push(normString(x.segs));
    });
  }

  abs(scope: Seg[] | undefined, x: PathExpr): Seg[] {
    if (x.self) return scope ?? [];
    if (x.root) return concat([], x.segs);
    return concat(scope, x.segs);
  }

  field(at: string, f: Field, src: Seg[] | undefined, tgt: Seg[] | undefined, targets: Map<string, string>): CompiledField | undefined {
    const out = this.name.direction === "out";
    const cf: CompiledField = { ...f, _inputs: [] };
    if (f.disposition === "unsupported") {
      this.unsupportedField(at, f, src);
      return cf;
    }
    let target: PathExpr;
    try {
      target = parsePath(f.target ?? "", "plain");
      if (target.root || target.self) throw new Error("not plain");
    } catch {
      this.add("invalid_target", `${at}.target`, `a target is a plain path of keys (${JSON.stringify(f.target ?? "")})`);
      return undefined;
    }
    cf._target = target;
    const key = normString(target.segs);
    for (const [other, where] of targets) {
      if (other === key || other.startsWith(key + ".") || key.startsWith(other + ".")) this.add("duplicate_target", `${at}.target`, `${key} overlaps the target of ${where}`);
    }
    targets.set(key, at);
    const tgtSegs = concat(tgt, target.segs);

    if ((f.each ?? "") !== "" || f.fields !== undefined) return this.group(at, cf, src, tgtSegs);

    const cls = f.class ?? "";
    if (cls === "") this.add("no_class", `${at}.class`, "every field that writes output declares the data class it writes");
    else if (!(CLASSES as readonly string[]).includes(cls)) this.add("unknown_class", `${at}.class`, `${JSON.stringify(cls)} is not C0 to C4 or secret`);
    else if (out && cls === "secret") this.add("secret_outbound", `${at}.class`, "a secret is never written into an outbound document");
    else if (out && classRank(cls) >= 3 && !(this.raw.legal_basis ?? "").trim()) this.add("personal_data_without_legal_basis", `${at}.class`, `a template that writes ${cls} data outbound declares its legal basis`);
    if (f.code_list && !(this.raw.code_lists ?? {})[f.code_list]) this.add("unknown_code_list", `${at}.code_list`, `${JSON.stringify(f.code_list)} is not a code list of this template`);
    if ((f.reason ?? "") !== "" || (f.canonical ?? "") !== "") this.add("not_unsupported", at, "reason and canonical belong to unsupported fields");
    let srcSegs: Seg[] = [];
    if ((f.source ?? "") !== "") {
      try {
        cf._source = parsePath(f.source!, "plain");
        srcSegs = this.abs(src, cf._source);
      } catch (err) {
        this.add("invalid_path", `${at}.source`, (err as Error).message);
      }
    }
    const critTarget = criticalSegs(tgtSegs);
    const critSource = criticalSegs(srcSegs);
    const canonical = normString(out ? srcSegs : tgtSegs);
    const hasDefault = f.default !== undefined && f.default !== null;
    switch (f.disposition) {
      case "mapped":
        if (!f.source) this.add("no_source", `${at}.source`, "a mapped field names its source");
        if (hasDefault || f.hook || f.inputs !== undefined || f.args !== undefined) this.add("mapped_extras", at, "a mapped field has a source only (use defaulted or computed)");
        this.coverage.mapped.push(canonical);
        break;
      case "defaulted":
        if (!hasDefault) this.add("no_default", `${at}.default`, "a defaulted field names its default");
        if (f.hook || f.inputs !== undefined || f.args !== undefined) this.add("defaulted_extras", at, "a defaulted field has a source and a default only");
        if (critTarget) this.add("compliance_critical_defaulted", `${at}.target`, `${f.target} is compliance-critical (${critTarget}): it is mapped from its source, never defaulted`);
        else if (critSource) this.add("compliance_critical_defaulted", `${at}.source`, `${f.source} is compliance-critical (${critSource}): it is mapped from its source, never defaulted`);
        if (!f.source) this.coverage.targets_without_source.push(normString(tgtSegs));
        else this.coverage.defaulted.push(canonical);
        break;
      case "computed":
        if (!this.hooks.field.has(f.hook ?? "")) this.add("unknown_hook", `${at}.hook`, `${JSON.stringify(f.hook ?? "")} is not a registered field hook`);
        if (f.source || hasDefault) this.add("computed_extras", at, "a computed field has a hook, inputs and arguments only");
        if (!f.inputs || f.inputs.length === 0) this.add("no_inputs", `${at}.inputs`, "a computed field names the inputs it reads");
        (f.inputs ?? []).forEach((input, i) => {
          let x: PathExpr;
          try {
            x = parsePath(input, "plain");
          } catch (err) {
            this.add("invalid_path", `${at}.inputs[${i}]`, (err as Error).message);
            return;
          }
          cf._inputs.push(x);
          if (out) this.coverage.computed.push(normString(this.abs(src, x)));
        });
        if (!out) this.coverage.computed.push(canonical);
        break;
      default:
        this.add("unknown_disposition", `${at}.disposition`, `${JSON.stringify(f.disposition ?? "")} is not mapped, defaulted, computed or unsupported`);
        return cf;
    }
    if ((CLASSES as readonly string[]).includes(cls)) {
      if (this.classes.highest === "" || classRank(cls) > classRank(this.classes.highest)) this.classes.highest = cls;
      if (classRank(cls) >= 3) this.classes.personal.push(normString(tgtSegs));
    }
    return cf;
  }

  group(at: string, cf: CompiledField, src: Seg[] | undefined, tgtSegs: Seg[]): CompiledField | undefined {
    if (cf.disposition && cf.disposition !== "mapped") this.add("group_disposition", `${at}.disposition`, "an each group maps its elements; its fields carry their own dispositions");
    if (cf.source || (cf.default !== undefined && cf.default !== null) || cf.hook || cf.code_list || cf.class) this.add("group_extras", at, "an each group has a target, each, fields and required only");
    let x: PathExpr;
    try {
      x = parsePath(cf.each ?? "", "plain");
      if (x.self) throw new Error("self");
    } catch {
      this.add("invalid_path", `${at}.each`, `each names a source array (${JSON.stringify(cf.each ?? "")})`);
      return cf;
    }
    cf._each = x;
    if (!cf.fields || cf.fields.length === 0) this.add("no_fields", `${at}.fields`, "an each group maps at least one field");
    const inner = eachOf(this.abs(src, x));
    const targets = new Map<string, string>();
    cf._fields = [];
    (cf.fields ?? []).forEach((g, i) => {
      const c = this.field(`${at}.fields[${i}]`, g, inner, eachOf(tgtSegs), targets);
      if (c) cf._fields!.push(c);
    });
    return cf;
  }

  unsupportedField(at: string, f: Field, src: Seg[] | undefined): void {
    if (f.target || (f.default !== undefined && f.default !== null) || f.hook || f.code_list || f.each || f.fields !== undefined) this.add("unsupported_extras", at, "an unsupported field names its source and reason only");
    let x: PathExpr;
    try {
      x = parsePath(f.source ?? "", "pattern");
    } catch (err) {
      this.add("invalid_path", `${at}.source`, `an unsupported field names the source it cannot carry: ${(err as Error).message}`);
      return;
    }
    if (!(f.reason ?? "").trim()) this.add("no_reason", `${at}.reason`, "an unsupported field says why the target cannot carry it");
    const segs = concat(src, x.segs);
    const c = criticalSegs(segs);
    if (c) this.add("compliance_critical_unsupported", `${at}.source`, `${f.source} is compliance-critical (${c}): a template that cannot carry it cannot map this document`);
    if (f.canonical) {
      const cc = isCritical(f.canonical);
      if (cc) this.add("compliance_critical_unsupported", `${at}.canonical`, `${f.canonical} is compliance-critical (${cc}): a template that cannot carry it cannot map this document`);
    }
    this.unsup.push({ pattern: segs, reason: f.reason ?? "" });
    this.coverage.unsupported.push(normString(segs));
  }

  finish(): void {
    const c = this.coverage;
    for (const k of ["mapped", "defaulted", "computed", "unsupported", "ignored", "targets_without_source", "critical_reviewed"] as const) {
      c[k] = [...new Set(c[k])].sort(byteOrder);
    }
    if (this.classes.highest === "") this.classes.highest = "C0";
    this.classes.personal.sort(byteOrder);
    if (this.raw.legal_basis) this.classes.legal_basis = this.raw.legal_basis;
  }
}

export function byteOrder(a: string, b: string): number {
  return Buffer.compare(Buffer.from(a), Buffer.from(b));
}

/** Decodes and validates a template; an InvalidTemplateError lists every problem. */
export function loadTemplate(v: Json, hooks: Registry): Template {
  let raw: Raw;
  try {
    raw = decodeTemplate(v);
  } catch (err) {
    throw new Error(`template is not valid JSON for ${FORMAT}: ${(err as Error).message}`);
  }
  const l = new Loader(raw, hooks);
  l.header();
  l.codeLists();
  l.ignoreEntries();
  const targets = new Map<string, string>();
  const fields: CompiledField[] = [];
  (raw.fields ?? []).forEach((f, i) => {
    const c = l.field(`fields[${i}]`, f, undefined, undefined, targets);
    if (c) fields.push(c);
  });
  if (!raw.fields || raw.fields.length === 0) l.add("no_fields", "fields", "a template maps at least one field");
  l.finish();
  if (l.problems.length > 0) throw new InvalidTemplateError(`${raw.id ?? ""}@${raw.version ?? ""}`, l.problems);
  return new Template(raw, l.name, fields, l.ignores, l.unsup, l.coverage, l.classes);
}

export { JsonNumber };
