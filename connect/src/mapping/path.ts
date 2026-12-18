// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Paths into a JSON tree (the Go engine's path.go, line for line). Keys are separated by dots (order.number). In a
// pattern (unsupported and ignore entries) a segment may end in [] for every element of an array (lines[].note) and
// may use * as in Go's path.Match (x_studio_*). "$." starts a source path at the document's root from inside an each
// group, and "." is the current element itself. Keys that contain ".", "[" or "]" cannot be addressed, so their
// values are always undeclared.

import { isObject, JsonNumber, type Json, type JsonObject } from "./json.ts";

export interface Seg {
  key: string;
  /** key[]: every element of the array at key (an empty key is a nested array). */
  each: boolean;
}

export interface PathExpr {
  raw: string;
  root: boolean;
  self: boolean;
  segs: Seg[];
}

export type PathKind = "plain" | "pattern";

/** Go's path.Match as a regular expression: * any run of characters but "/", ? one, [...] a class ([^...] negated). */
function globRegex(pattern: string): RegExp {
  let out = "^";
  for (let i = 0; i < pattern.length; i++) {
    const c = pattern[i]!;
    if (c === "*") out += "[^/]*";
    else if (c === "?") out += "[^/]";
    else if (c === "[") {
      const end = pattern.indexOf("]", i + 1);
      if (end < 0) throw new Error("syntax error in pattern");
      let cls = pattern.slice(i + 1, end);
      if (cls.startsWith("^")) cls = "^" + cls.slice(1).replace(/[\\\]]/g, "\\$&");
      else cls = cls.replace(/[\\\]^]/g, "\\$&");
      if (cls === "" || cls === "^") throw new Error("syntax error in pattern");
      out += `[${cls}]`;
      i = end;
    } else if (c === "\\") {
      const next = pattern[++i];
      if (next === undefined) throw new Error("syntax error in pattern");
      out += next.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");
    } else out += c.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");
  }
  return new RegExp(out + "$", "u");
}

const globCache = new Map<string, RegExp>();

export function globMatch(pattern: string, name: string): boolean {
  let re = globCache.get(pattern);
  if (!re) {
    re = globRegex(pattern);
    globCache.set(pattern, re);
  }
  return re.test(name);
}

export function parsePath(p: string, kind: PathKind): PathExpr {
  const x: PathExpr = { raw: p, root: false, self: false, segs: [] };
  if (p === "." && kind === "plain") {
    x.self = true;
    return x;
  }
  if (p.startsWith("$.") && kind === "plain") {
    x.root = true;
    p = p.slice(2);
  }
  if (p === "") throw new Error("empty path");
  for (const part of p.split(".")) {
    const s: Seg = { key: part, each: false };
    if (part.endsWith("[]")) {
      if (kind !== "pattern") throw new Error(`path ${JSON.stringify(x.raw)}: [] is allowed only in unsupported and ignore entries (use an each group)`);
      s.each = true;
      s.key = part.slice(0, -2);
    }
    if (s.key === "" || /[[\]$]/.test(s.key)) throw new Error(`path ${JSON.stringify(x.raw)}: ${JSON.stringify(part)} is not a key`);
    if (s.key.includes("*")) {
      if (kind !== "pattern") throw new Error(`path ${JSON.stringify(x.raw)}: * is allowed only in unsupported and ignore entries`);
      try {
        globRegex(s.key);
      } catch (err) {
        throw new Error(`path ${JSON.stringify(x.raw)}: ${(err as Error).message}`);
      }
    }
    x.segs.push(s);
  }
  return x;
}

export function normString(segs: Seg[]): string {
  let b = "";
  segs.forEach((s, i) => {
    if (s.key === "") {
      b += "[]";
      return;
    }
    if (i > 0) b += ".";
    b += s.key;
    if (s.each) b += "[]";
  });
  return b;
}

export function concat(scope: Seg[] | undefined, rel: Seg[]): Seg[] {
  return [...(scope ?? []).map((s) => ({ ...s })), ...rel.map((s) => ({ ...s }))];
}

/** Marks the last segment as iterated (the scope of an each group's elements). */
export function eachOf(segs: Seg[]): Seg[] {
  const out = segs.map((s) => ({ ...s }));
  if (out.length === 0 || out[out.length - 1]!.each) {
    out.push({ key: "", each: true });
    return out;
  }
  out[out.length - 1]!.each = true;
  return out;
}

export function escKey(k: string): string {
  if (!/[.[\]\\]/.test(k)) return k;
  return k.replace(/[\\.[\]]/g, "\\$&");
}

export function joinKey(base: string, k: string): string {
  return base === "" ? escKey(k) : `${base}.${escKey(k)}`;
}

export function joinIndex(base: string, i: number): string {
  return `${base}[${i}]`;
}

/** null, "", [] and {} carry nothing. */
export function populated(v: Json | undefined): boolean {
  if (v === null || v === undefined) return false;
  if (typeof v === "string") return v !== "";
  if (Array.isArray(v)) return v.length > 0;
  if (isObject(v)) return Object.keys(v).length > 0;
  return true;
}

export interface Leaf {
  /** lines[0].quantity.value */
  concrete: string;
  /** The concrete paths of the leaf and every container above it. */
  ancestors: string[];
  /** lines[].quantity.value */
  norm: Seg[];
  value: Json;
}

/** Go sorts map keys bytewise; JavaScript's default sort compares UTF-16 code units, which agrees for the BMP. */
function sortedKeys(o: JsonObject): string[] {
  return Object.keys(o).sort((a, b) => (Buffer.compare(Buffer.from(a), Buffer.from(b))));
}

export function leaves(doc: JsonObject): Leaf[] {
  const out: Leaf[] = [];
  const walk = (v: Json, concrete: string, anc: string[], norm: Seg[]): void => {
    if (isObject(v)) {
      for (const k of sortedKeys(v)) {
        const c = joinKey(concrete, k);
        walk(v[k]!, c, [...anc, c], [...norm.map((s) => ({ ...s })), { key: k, each: false }]);
      }
      return;
    }
    if (Array.isArray(v)) {
      v.forEach((e, i) => {
        const c = joinIndex(concrete, i);
        walk(e, c, [...anc, c], eachOf(norm));
      });
      return;
    }
    if (populated(v)) out.push({ concrete, ancestors: anc, norm, value: v });
  };
  walk(doc, "", [], []);
  return out;
}

/** A pattern covers a leaf when it is a segment-wise prefix of the leaf's normalised path. */
export function matches(pattern: Seg[], norm: Seg[]): boolean {
  if (pattern.length > norm.length) return false;
  for (let i = 0; i < pattern.length; i++) {
    const p = pattern[i]!;
    const n = norm[i]!;
    if (p.each && !n.each) return false;
    if (p.key === n.key) continue;
    let ok = false;
    try {
      ok = globMatch(p.key, n.key);
    } catch {
      ok = false;
    }
    if (!ok) return false;
  }
  return true;
}

export interface Scope {
  value: Json;
  concrete: string;
}

/** Reads a plain path from a scope: the value, its concrete path, and whether it is populated. */
export function get(sc: Scope, root: Scope, x: PathExpr): { value: Json; concrete: string; ok: boolean } {
  if (x.self) return { value: sc.value, concrete: sc.concrete, ok: populated(sc.value) };
  const start = x.root ? root : sc;
  let cur: Json = start.value;
  let c = start.concrete;
  for (const s of x.segs) {
    if (!isObject(cur) || !Object.prototype.hasOwnProperty.call(cur, s.key)) return { value: null, concrete: "", ok: false };
    cur = cur[s.key]!;
    c = joinKey(c, s.key);
  }
  return { value: cur, concrete: c, ok: populated(cur) };
}

/** Writes v at a plain path of an output object, creating objects on the way. */
export function set(out: JsonObject, x: PathExpr, v: Json): void {
  let m = out;
  x.segs.forEach((s, i) => {
    if (i === x.segs.length - 1) {
      if (Object.prototype.hasOwnProperty.call(m, s.key)) throw new Error(`target ${JSON.stringify(x.raw)} is written twice`);
      m[s.key] = v;
      return;
    }
    if (!Object.prototype.hasOwnProperty.call(m, s.key)) {
      const n: JsonObject = {};
      m[s.key] = n;
      m = n;
      return;
    }
    const next = m[s.key];
    if (!isObject(next)) throw new Error(`target ${JSON.stringify(x.raw)} crosses a value that is not an object`);
    m = next;
  });
}

/** The text of a scalar for code lists and keys: strings, numbers as written, booleans. */
export function keyText(v: Json | undefined): string | undefined {
  if (typeof v === "string") return v;
  if (v instanceof JsonNumber) return v.text;
  if (typeof v === "boolean") return v ? "true" : "false";
  return undefined;
}
