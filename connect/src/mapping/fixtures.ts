// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The fixture runner (the Go engine's fixtures.go): templates are tested by their fixtures, and the same fixture files
// pass in both runtimes. Layout, one directory per version:
//
//   <root>/<system>/<object>/<direction>/<version>/template.json
//   <root>/<system>/<object>/<direction>/<version>/fixtures/<case>.json
//
// A fixture: {"description", "options": {"allow_partial", "personal_data_enabled", "profile"}, "input",
// "expect": {"output", "dropped_fields"} | {"refused": [{"code", "field", "critical"?}]}}.

import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, sep } from "node:path";

import { Engine, RefusedError, type Options, type Refusal } from "./engine.ts";
import { isObject, JsonNumber, parseJSON, stringifyJSON, type Json } from "./json.ts";
import { joinIndex, joinKey } from "./path.ts";
import { byteOrder, type Certification, type Coverage, type DataClassReport } from "./template.ts";

export const TEMPLATE_FILE = "template.json";

export interface FixtureResult {
  name: string;
  passed: boolean;
  failures: string[];
}

export interface TemplateReport {
  dir: string;
  template?: string;
  failures: string[];
  fixtures: FixtureResult[];
  coverage?: Coverage;
  data_classes?: DataClassReport;
  certification?: Certification;
}

export function passed(r: TemplateReport): boolean {
  return r.failures.length === 0;
}

function walk(dir: string, out: string[]): void {
  for (const name of readdirSync(dir).sort()) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (name === TEMPLATE_FILE) out.push(dir);
  }
}

/** Loads every template under root and runs its fixtures; one report per template directory, sorted. */
export function runDir(root: string, engine = new Engine()): TemplateReport[] {
  const dirs: string[] = [];
  walk(root, dirs);
  return dirs
    .map((d) => relative(root, d).split(sep).join("/"))
    .sort(byteOrder)
    .map((d) => runTemplateDir(root, d, engine));
}

function runTemplateDir(root: string, dir: string, engine: Engine): TemplateReport {
  const rep: TemplateReport = { dir, failures: [], fixtures: [] };
  let t;
  try {
    t = engine.load(readFileSync(join(root, dir, TEMPLATE_FILE), "utf8"));
  } catch (err) {
    rep.failures.push(`${TEMPLATE_FILE}: ${(err as Error).message}`);
    return rep;
  }
  rep.template = t.ref;
  const want = [t.name.system, t.name.object, t.name.direction, t.version].join("/");
  if (dir !== want) rep.failures.push(`template ${t.ref} is in ${dir}; it belongs in ${want}`);
  rep.coverage = t.coverage();
  rep.data_classes = t.dataClasses();
  rep.certification = t.certify();
  let entries: string[] = [];
  try {
    entries = readdirSync(join(root, dir, "fixtures")).sort(byteOrder);
  } catch {
    entries = [];
  }
  for (const name of entries) {
    if (!name.endsWith(".json")) continue;
    const res = runFixture(join(root, dir, "fixtures", name), t, engine);
    res.name = `fixtures/${name}`;
    rep.fixtures.push(res);
    for (const f of res.failures) rep.failures.push(`${res.name}: ${f}`);
  }
  if (rep.fixtures.length === 0) rep.failures.push("no fixtures: every template has at least one fixtures/<case>.json");
  return rep;
}

const FIXTURE_KEYS = new Set(["description", "options", "input", "expect"]);
const OPTION_KEYS = new Set(["allow_partial", "personal_data_enabled", "profile"]);
const EXPECT_KEYS = new Set(["output", "dropped_fields", "refused"]);

function runFixture(file: string, t: ReturnType<Engine["load"]>, engine: Engine): FixtureResult {
  const res: FixtureResult = { name: "", passed: false, failures: [] };
  const fail = (s: string) => res.failures.push(s);
  let fx: Json;
  try {
    fx = parseJSON(readFileSync(file, "utf8"));
    if (!isObject(fx)) throw new Error("want an object");
    for (const k of Object.keys(fx)) if (!FIXTURE_KEYS.has(k)) throw new Error(`json: unknown field ${JSON.stringify(k)}`);
    for (const k of Object.keys(isObject(fx["options"]) ? fx["options"] : {})) if (!OPTION_KEYS.has(k)) throw new Error(`json: unknown field ${JSON.stringify(k)}`);
    for (const k of Object.keys(isObject(fx["expect"]) ? fx["expect"] : {})) if (!EXPECT_KEYS.has(k)) throw new Error(`json: unknown field ${JSON.stringify(k)}`);
  } catch (err) {
    fail(`not a fixture: ${(err as Error).message}`);
    return res;
  }
  const expect = isObject(fx["expect"]) ? fx["expect"] : {};
  const output = expect["output"];
  const hasOutput = output !== undefined && output !== null;
  const refused = Array.isArray(expect["refused"]) ? expect["refused"] : [];
  const dropped = Array.isArray(expect["dropped_fields"]) ? (expect["dropped_fields"] as string[]) : [];
  if (hasOutput === refused.length > 0) {
    fail("expect names either an output or the refusals");
    return res;
  }
  if (refused.length > 0 && dropped.length > 0) {
    fail("a refused message drops nothing: expect.dropped_fields belongs with an output");
    return res;
  }
  const o = isObject(fx["options"]) ? fx["options"] : {};
  const opts: Options = { allowPartial: o["allow_partial"] === true, personalDataEnabled: o["personal_data_enabled"] === true };
  if (isObject(o["profile"])) opts.profile = JSON.parse(stringifyJSON(o["profile"])) as Options["profile"];
  const input = fx["input"];
  try {
    if (!isObject(input)) throw new Error("the input is not a JSON object");
    const got = engine.run(t, input, opts);
    if (!hasOutput) fail(`mapped, but refusals were expected: ${refused.map((r) => isObject(r) ? `${r["field"]} ${r["code"]}` : "").join(", ")}`);
    else {
      for (const d of diffJSON("", output, got.output)) fail(`output ${d}`);
      const want = [...dropped].sort(byteOrder);
      if (stringifyJSON(want) !== stringifyJSON(got.dropped_fields)) fail(`dropped_fields: want [${want.join(" ")}], got [${got.dropped_fields.join(" ")}]`);
    }
  } catch (err) {
    if (err instanceof RefusedError) {
      if (hasOutput) fail(`refused, but an output was expected: ${err.message}`);
      else compareRefusals(refused, err.refusals, fail);
    } else fail((err as Error).message);
  }
  res.passed = res.failures.length === 0;
  return res;
}

function compareRefusals(want: Json[], got: Refusal[], fail: (s: string) => void): void {
  const used = got.map(() => false);
  for (const w of want) {
    if (!isObject(w)) continue;
    const i = got.findIndex((g, j) => !used[j] && g.code === w["code"] && g.field === w["field"] &&
      (w["critical"] === undefined || w["critical"] === (g.critical === true)));
    if (i < 0) fail(`expected refusal ${w["field"]} ${w["code"]} was not raised`);
    else used[i] = true;
  }
  got.forEach((g, i) => {
    if (!used[i]) fail(`unexpected refusal ${g.field} ${g.code} (${g.detail})`);
  });
}

function show(v: Json | undefined): string {
  return v === undefined ? "undefined" : stringifyJSON(v);
}

/** Where two decoded JSON trees differ; numbers compare as written ("2" is not "2.00"). */
export function diffJSON(at: string, want: Json, got: Json): string[] {
  const label = at === "" ? "(root)" : at;
  if (isObject(want)) {
    if (!isObject(got)) return [`at ${label}: want an object, got ${show(got)}`];
    const names = [...new Set([...Object.keys(want), ...Object.keys(got)])].sort(byteOrder);
    const out: string[] = [];
    for (const k of names) {
      const p = joinKey(at, k);
      const wHas = Object.prototype.hasOwnProperty.call(want, k);
      const gHas = Object.prototype.hasOwnProperty.call(got, k);
      if (!gHas) out.push(`at ${p}: missing, want ${show(want[k])}`);
      else if (!wHas) out.push(`at ${p}: unexpected ${show(got[k])}`);
      else out.push(...diffJSON(p, want[k]!, got[k]!));
    }
    return out;
  }
  if (Array.isArray(want)) {
    if (!Array.isArray(got)) return [`at ${label}: want an array, got ${show(got)}`];
    if (want.length !== got.length) return [`at ${label}: want ${want.length} elements, got ${got.length}`];
    return want.flatMap((w, i) => diffJSON(joinIndex(at, i), w, got[i]!));
  }
  return show(want) === show(got) ? [] : [`at ${label}: want ${show(want)}, got ${show(got)}`];
}

export { JsonNumber };
