// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Running a template (the Go engine's engine.go). Refuse by default: after a document is mapped, every populated value
// of the source must have been read by a field or covered by an ignore entry. A value of a field the template declares
// unsupported refuses the message (unsupported_field) unless allowPartial, and then dropped_fields lists it exactly;
// an undeclared value refuses it even with allowPartial; a compliance-critical value is never dropped.

import { criticalSegs, isCritical } from "./critical.ts";
import { builtins, type Registry } from "./hooks.ts";
import { deepCopy, isObject, parseJSON, type Json, type JsonObject } from "./json.ts";
import { get, joinIndex, joinKey, keyText, leaves, matches, normString, parsePath, set, type Leaf, type Scope, type Seg } from "./path.ts";
import { byteOrder, classRank, loadTemplate, type CompiledField, type Template } from "./template.ts";

export interface Profile {
  /** Entries that replace those of the template's overridable code lists. */
  code_lists?: Record<string, Record<string, string>>;
  /**
   * By party (its org_ ID), the organisation's consent flag for rendering a party that is an individual or a sole
   * trader (its name is C3 personal data; see individualParties). Only true lets it through; false or absent refuses
   * the message with individual_party_not_consented.
   */
  individual_name_consent?: Record<string, boolean>;
}

export interface Options {
  /** Let a message through with the values of unsupported fields left out (never critical or undeclared ones). */
  allowPartial?: boolean;
  /** The connection's owner enabled C3 and C4 data in this outbound document. */
  personalDataEnabled?: boolean;
  profile?: Profile;
}

export interface Result {
  template: string;
  document?: string;
  output: JsonObject;
  dropped_fields: string[];
}

export interface Refusal {
  code: string;
  template: string;
  field: string;
  document?: string;
  detail: string;
  critical?: boolean;
}

export class RefusedError extends Error {
  readonly template: string;
  readonly document: string | undefined;
  readonly refusals: Refusal[];
  constructor(template: string, document: string | undefined, refusals: Refusal[]) {
    super(`template ${template} refused${document ? ` document ${document}` : ""}: ${refusals.map((r) => `${r.field} ${r.code} (${r.detail})`).join("; ")}`);
    this.name = "RefusedError";
    this.template = template;
    this.document = document;
    this.refusals = refusals;
  }
}

class Run {
  root: Scope = { value: null, concrete: "" };
  doc: string | undefined;
  consumed = new Set<string>();
  refusals: Refusal[] = [];
  readonly engine: Engine;
  readonly t: Template;
  readonly opts: Options;
  constructor(engine: Engine, t: Template, opts: Options) {
    this.engine = engine;
    this.t = t;
    this.opts = opts;
  }

  refuse(code: string, field: string, detail: string, critical: boolean): void {
    const r: Refusal = { code, template: this.t.ref, field, detail };
    if (this.doc) r.document = this.doc;
    if (critical) r.critical = true;
    this.refusals.push(r);
  }

  /**
   * The C3-name rule (the Go engine's individualParties): a party that is an individual or a sole trader is rendered
   * only when the partner profile records the organisation's consent for that party; otherwise the message is refused
   * (individual_party_not_consented). A party the template does not read needs no consent. The is_individual flags
   * are the engine's to read.
   */
  individualParties(doc: JsonObject): void {
    const parties = individualParties(doc);
    const flags = new Set(parties.filter((p) => p.flag !== "").map((p) => p.flag));
    for (const p of parties) {
      if (p.flag !== "") this.consumed.add(p.flag);
      if (!p.individual || !this.reads(p.path, flags)) continue;
      if (p.id !== "" && this.opts.profile?.individual_name_consent?.[p.id] === true) continue;
      const field = p.path === "" ? "." : p.path;
      const detail = p.id === ""
        ? `${field} is an individual or a sole trader: its name is C3 personal data, and the party has no id, so no consent in the connection's partner profile can name it; nothing was rendered`
        : `${field} is an individual or a sole trader: its name is C3 personal data, rendered only when the connection's partner profile records the organisation's consent for this party (individual_name_consent for ${p.id}); nothing was rendered`;
      this.refuse("individual_party_not_consented", field, detail, false);
    }
  }

  reads(path: string, flags: Set<string>): boolean {
    for (const c of this.consumed) {
      if (flags.has(c)) continue;
      if (path === "" || c === path || c.startsWith(`${path}.`) || c.startsWith(`${path}[`)) return true;
    }
    return false;
  }

  refused(): RefusedError {
    const sorted = this.refusals
      .map((r, i) => ({ r, i }))
      .sort((a, b) => byteOrder(a.r.field, b.r.field) || byteOrder(a.r.code, b.r.code) || a.i - b.i)
      .map((x) => x.r);
    return new RefusedError(this.t.ref, this.doc, sorted);
  }

  prepare(doc: JsonObject): JsonObject {
    let before = leaves(doc);
    for (const s of this.t.prepare) {
      const h = this.engine.hooks.prepare.get(s.hook);
      if (!h) {
        this.refuse("hook_failed", `prepare:${s.hook}`, "the engine has no prepare hook of this name", false);
        return doc;
      }
      let next: JsonObject;
      let consumed: string[];
      try {
        ({ doc: next, consumed } = h(deepCopy(doc), s.args));
      } catch (err) {
        this.refuse("hook_failed", `prepare:${s.hook}`, (err as Error).message, false);
        return doc;
      }
      const pats: Seg[][] = [];
      for (const c of consumed) {
        try {
          pats.push(parsePath(c, "pattern").segs);
        } catch (err) {
          this.refuse("hook_failed", `prepare:${s.hook}`, `the hook declared an invalid consumed path: ${(err as Error).message}`, false);
          return doc;
        }
      }
      const after = leaves(next);
      const have = new Set(after.map((lf) => normString(lf.norm)));
      for (const lf of before) {
        if (pats.some((p) => matches(p, lf.norm)) || have.has(normString(lf.norm))) continue;
        this.refuse("hook_dropped_field", lf.concrete, `prepare hook ${s.hook} removed this value without consuming it`, criticalSegs(lf.norm) !== undefined);
      }
      doc = next;
      before = after;
    }
    return doc;
  }

  isConsumed(lf: Leaf): boolean {
    return lf.ancestors.some((a) => this.consumed.has(a));
  }

  fields(fs: CompiledField[], sc: Scope, out: JsonObject): void {
    for (const f of fs) {
      if (f.disposition === "unsupported") continue;
      if ((f.each ?? "") !== "") {
        this.group(f, sc, out);
        continue;
      }
      if (f.disposition === "mapped") {
        const g = get(sc, this.root, f._source!);
        if (!g.ok) {
          if (f.required) this.refuse("missing_required", at(sc, f.source!), "the template requires this field", false);
          continue;
        }
        this.consumed.add(g.concrete);
        this.write(f, out, g.value, g.concrete);
      } else if (f.disposition === "defaulted") {
        let v: Json = null;
        let c = "";
        let ok = false;
        if (f._source) ({ value: v, concrete: c, ok } = get(sc, this.root, f._source));
        if (ok) this.consumed.add(c);
        else {
          v = deepCopy(f.default as Json);
          c = f.target!;
        }
        this.write(f, out, v, c);
      } else if (f.disposition === "computed") {
        const ins: Json[] = [];
        let first = f.target!;
        f._inputs.forEach((x, i) => {
          const g = get(sc, this.root, x);
          if (g.ok) this.consumed.add(g.concrete);
          ins.push(g.ok ? g.value : null);
          if (i === 0) first = at(sc, f.inputs![0]!);
        });
        const h = this.engine.hooks.field.get(f.hook!);
        if (!h) {
          this.refuse("hook_failed", first, `the engine has no field hook ${f.hook}`, false);
          continue;
        }
        let v: Json | undefined;
        try {
          v = h(ins, f.args ?? {});
        } catch (err) {
          this.refuse("hook_failed", first, `${f.hook}: ${(err as Error).message}`, false);
          continue;
        }
        if (v === undefined || v === null) {
          if (f.required) this.refuse("missing_required", first, "the template requires this field", false);
          continue;
        }
        this.write(f, out, v, first);
      }
    }
  }

  group(f: CompiledField, sc: Scope, out: JsonObject): void {
    const g = get(sc, this.root, f._each!);
    if (!g.ok) {
      if (f.required) this.refuse("missing_required", at(sc, f.each!), "the template requires this field", false);
      return;
    }
    if (!Array.isArray(g.value)) {
      this.refuse("type_mismatch", g.concrete, "each names an array", false);
      return;
    }
    const items: Json[] = g.value.map((e, i) => {
      const item: JsonObject = {};
      this.fields(f._fields ?? [], { value: e, concrete: joinIndex(g.concrete, i) }, item);
      return item;
    });
    try {
      set(out, f._target!, items);
    } catch (err) {
      this.refuse("type_mismatch", g.concrete, (err as Error).message, false);
    }
  }

  write(f: CompiledField, out: JsonObject, v: Json, field: string): void {
    if (f.code_list) {
      const key = keyText(v);
      if (key === undefined) {
        this.refuse("type_mismatch", field, `code list ${f.code_list} translates text, numbers and booleans only`, false);
        return;
      }
      const code = this.code(f.code_list, key);
      if (code === undefined) {
        this.refuse("unmapped_code", field, `code ${JSON.stringify(key)} has no entry in code list ${f.code_list}; it is never guessed`, isCritical(field) !== undefined);
        return;
      }
      v = code;
    }
    if (this.t.name.direction === "out" && classRank(f.class ?? "") >= 3 && !this.opts.personalDataEnabled) {
      this.refuse("personal_data_not_enabled", field, `${f.class} data is written only when the connection's owner has enabled it`, false);
      return;
    }
    try {
      set(out, f._target!, v);
    } catch (err) {
      this.refuse("type_mismatch", field, (err as Error).message, false);
    }
  }

  code(list: string, key: string): string | undefined {
    const cl = this.t.codeLists[list]!;
    if (cl.overridable) {
      const c = this.opts.profile?.code_lists?.[list]?.[key];
      if (c !== undefined) return c;
    }
    return Object.prototype.hasOwnProperty.call(cl.entries, key) ? cl.entries[key] : undefined;
  }
}

function at(sc: Scope, raw: string): string {
  if (raw.startsWith("$.")) return raw.slice(2);
  if (raw === ".") return sc.concrete;
  return sc.concrete === "" ? raw : `${sc.concrete}.${raw}`;
}

/** Loads and runs templates with one registry of code hooks. */
export class Engine {
  readonly hooks: Registry;
  constructor(hooks?: Registry) {
    this.hooks = hooks ?? builtins();
  }

  /** Decodes and validates a template (text or decoded JSON); unknown keys are refused. */
  load(raw: string | Json): Template {
    return loadTemplate(typeof raw === "string" ? parseJSON(raw) : raw, this.hooks);
  }

  /** Maps a JSON document (text, or decoded with parseJSON); a refused message throws RefusedError. */
  run(t: Template, input: string | JsonObject, opts: Options = {}): Result {
    const doc = typeof input === "string" ? parseJSON(input) : input;
    if (!isObject(doc)) throw new Error("the input is not a JSON object");
    for (const n of Object.keys(opts.profile?.code_lists ?? {}).sort()) {
      const cl = t.codeLists[n];
      if (!cl) throw new Error(`the partner profile overrides code list ${n}, which template ${t.ref} does not have`);
      if (!cl.overridable) throw new Error(`the partner profile overrides code list ${n}, which template ${t.ref} does not let a profile override`);
    }
    let copy = deepCopy(doc);
    const r = new Run(this, t, opts);
    if (t.documentNumber) {
      const x = parsePath(t.documentNumber, "plain");
      const g = get({ value: copy, concrete: "" }, { value: copy, concrete: "" }, x);
      if (g.ok) r.doc = keyText(g.value);
    }
    copy = r.prepare(copy);
    if (r.refusals.length > 0) throw r.refused();
    r.root = { value: copy, concrete: "" };
    const out: JsonObject = {};
    r.fields(t.fields, r.root, out);
    if (t.name.direction === "out") r.individualParties(copy);
    const dropped: string[] = [];
    for (const lf of leaves(copy)) {
      if (r.isConsumed(lf)) continue;
      const concept = criticalSegs(lf.norm);
      const crit = concept !== undefined;
      const ig = matchIgnore(t, lf.norm);
      if (ig && (!crit || ig.reviewed)) continue;
      const us = t.unsupported.find((u) => matches(u.pattern, lf.norm));
      if (us) {
        if (crit) r.refuse("unsupported_field", lf.concrete, `the template cannot carry it (${us.reason}), and it is compliance-critical (${concept}): never dropped, even with allow_partial`, true);
        else if (opts.allowPartial) dropped.push(lf.concrete);
        else r.refuse("unsupported_field", lf.concrete, `the template cannot carry it (${us.reason}); allow_partial would leave it out`, false);
        continue;
      }
      r.refuse("undeclared_field", lf.concrete, crit ? `the template does not declare this compliance-critical field (${concept}); it is never dropped` : "the template does not declare this field; it is refused even with allow_partial", crit);
    }
    if (r.refusals.length > 0) throw r.refused();
    dropped.sort(byteOrder);
    const result: Result = { template: t.ref, output: out, dropped_fields: dropped };
    if (r.doc) result.document = r.doc;
    return result;
  }
}

function matchIgnore(t: Template, norm: Seg[]): { reviewed: boolean } | undefined {
  let best: { reviewed: boolean } | undefined;
  for (const ig of t.ignores) {
    if (matches(ig.pattern, norm) && (!best || ig.reviewed)) best = ig;
  }
  return best;
}

/** A party of a document as the C3-name rule sees it (the Go engine's mapping.Party). */
export interface Party {
  path: string;
  id: string;
  individual: boolean;
  flag: string;
}

const individualPIN = (pin: Json | undefined): boolean => typeof pin === "string" && pin.trim().toUpperCase().startsWith("A");

/**
 * The parties of a document whose name is C3 personal data, and every is_individual flag, sorted by path (the Go
 * engine's IndividualParties): an object with is_individual true, an individual's (A-prefixed) kra_pin, or named by
 * an individual's <key>_tax_id in the object that holds it (an invoice's seller_tax_id for seller).
 */
export function individualParties(doc: JsonObject): Party[] {
  const byPath = new Map<string, Party>();
  const party = (path: string): Party => {
    let p = byPath.get(path);
    if (!p) {
      p = { path, id: "", individual: false, flag: "" };
      byPath.set(path, p);
    }
    return p;
  };
  const walk = (v: Json, at: string): void => {
    if (Array.isArray(v)) {
      v.forEach((x, i) => walk(x, joinIndex(at, i)));
      return;
    }
    if (!isObject(v)) return;
    const p = party(at);
    const flag = v["is_individual"];
    if (typeof flag === "boolean") {
      p.flag = joinKey(at, "is_individual");
      p.individual = p.individual || flag;
    }
    if (individualPIN(v["kra_pin"])) p.individual = true;
    if (typeof v["id"] === "string") p.id = v["id"];
    for (const [k, x] of Object.entries(v)) {
      const role = k.endsWith("_tax_id") ? k.slice(0, -"_tax_id".length) : "";
      if (role !== "" && individualPIN(x) && isObject(v[role])) party(joinKey(at, role)).individual = true;
      walk(x, joinKey(at, k));
    }
  };
  walk(doc, "");
  return [...byPath.values()].filter((p) => p.individual || p.flag !== "").sort((a, b) => byteOrder(a.path, b.path));
}
