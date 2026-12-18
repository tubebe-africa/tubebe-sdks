// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Reviewed code hooks (the Go engine's hooks.go). A hook is code added by a reviewed change, never by a template, and
// must be deterministic: no clock, randomness, network or file access. The built-ins match the Go engine exactly, so
// a template runs the same in the API and in @tubebe/connect.

import { Decimal } from "../decimal.ts";
import { deepCopy, isObject, JsonNumber, type Json, type JsonObject } from "./json.ts";
import { keyText } from "./path.ts";

/** Computes one output value from its inputs (null for an absent input) and the template's constant arguments. */
export type FieldHook = (inputs: Json[], args: JsonObject) => Json | undefined;

/**
 * Rewrites a copy of the whole source document before the fields are mapped. Returns the new document and the
 * patterns of the source values it consumed; every other populated value must survive (hook_dropped_field).
 */
export type PrepareHook = (doc: JsonObject, args: JsonObject) => { doc: JsonObject; consumed: string[] };

export class Registry {
  readonly field = new Map<string, FieldHook>();
  readonly prepare = new Map<string, PrepareHook>();

  addField(name: string, h: FieldHook): this {
    if (this.field.has(name)) throw new Error(`mapping: field hook ${name} registered twice`);
    this.field.set(name, h);
    return this;
  }

  addPrepare(name: string, h: PrepareHook): this {
    if (this.prepare.has(name)) throw new Error(`mapping: prepare hook ${name} registered twice`);
    this.prepare.set(name, h);
    return this;
  }
}

function argString(args: JsonObject, name: string, def: string): string {
  if (!Object.prototype.hasOwnProperty.call(args, name)) return def;
  const v = args[name];
  if (typeof v !== "string" || v === "") throw new Error(`argument ${name} is not a non-empty string`);
  return v;
}

function lookupDotted(doc: JsonObject, p: string): { value: Json; ok: boolean } {
  let cur: Json = doc;
  for (const k of p.split(".")) {
    if (!isObject(cur) || !Object.prototype.hasOwnProperty.call(cur, k)) return { value: null, ok: false };
    cur = cur[k]!;
  }
  return { value: cur, ok: true };
}

function setDotted(doc: JsonObject, p: string, v: Json): void {
  const keys = p.split(".");
  let m = doc;
  for (const k of keys.slice(0, -1)) {
    const next = m[k];
    if (!isObject(next)) {
      if (Object.prototype.hasOwnProperty.call(m, k)) throw new Error(`${p} is not an object`);
      const n: JsonObject = {};
      m[k] = n;
      m = n;
    } else m = next;
  }
  m[keys[keys.length - 1]!] = v;
}

function deleteDotted(doc: JsonObject, p: string): void {
  const keys = p.split(".");
  const walk = (m: JsonObject, i: number): void => {
    if (i === keys.length - 1) {
      delete m[keys[i]!];
      return;
    }
    const next = m[keys[i]!];
    if (!isObject(next)) return;
    walk(next, i + 1);
    if (Object.keys(next).length === 0) delete m[keys[i]!];
  };
  walk(doc, 0);
}

/** expand_order_lines: every order line becomes a response line; an unlisted line is accepted in full. */
export const expandOrderLines: PrepareHook = (doc, args) => {
  const orderPath = argString(args, "order_lines", "order.lines");
  const linesPath = argString(args, "lines", "lines");
  const order = lookupDotted(doc, orderPath);
  if (!order.ok) throw new Error(`${orderPath} is absent: every order line is needed to answer each one`);
  if (!Array.isArray(order.value)) throw new Error(`${orderPath} is not an array`);
  const answers = new Map<string, JsonObject>();
  const resp = lookupDotted(doc, linesPath);
  if (resp.ok && resp.value !== null) {
    if (!Array.isArray(resp.value)) throw new Error(`${linesPath} is not an array`);
    resp.value.forEach((e, i) => {
      if (!isObject(e)) throw new Error(`${linesPath}[${i}] is not an object`);
      const id = keyText(e["line_id"]);
      if (!id) throw new Error(`${linesPath}[${i}] has no line_id`);
      if (answers.has(id)) throw new Error(`${linesPath} answers line ${id} twice`);
      answers.set(id, e);
    });
  }
  const seen = new Set<string>();
  const merged: Json[] = order.value.map((e, i) => {
    if (!isObject(e)) throw new Error(`${orderPath}[${i}] is not an object`);
    const id = keyText(e["line_id"]);
    if (!id) throw new Error(`${orderPath}[${i}] has no line_id`);
    const line = deepCopy(e);
    const a = answers.get(id);
    if (a) {
      for (const [k, v] of Object.entries(a)) line[k] = deepCopy(v);
      seen.add(id);
    } else if (Object.prototype.hasOwnProperty.call(e, "quantity")) {
      line["accepted_quantity"] = deepCopy(e["quantity"]!);
    }
    return line;
  });
  for (const id of answers.keys()) if (!seen.has(id)) throw new Error(`${linesPath} answers line ${id}, which is not a line of the order`);
  deleteDotted(doc, orderPath);
  setDotted(doc, linesPath, merged);
  return { doc, consumed: [orderPath] };
};

/** A decimal string, a JSON number, or the value of a Quantity or Money object; with its unit or currency. */
function decimalOf(v: Json): { d: Decimal; unit: string } {
  let unit = "";
  if (isObject(v)) {
    if (typeof v["unit"] === "string") unit = v["unit"];
    if (unit === "" && typeof v["currency"] === "string") unit = v["currency"];
    v = Object.prototype.hasOwnProperty.call(v, "amount") ? v["amount"]! : (v["value"] ?? null);
  }
  const s = keyText(v);
  if (s === undefined || s === "") throw new Error("not a decimal");
  const d = Decimal.parse(s);
  if (!d) throw new Error(`${JSON.stringify(s)} is not a decimal`);
  return { d, unit };
}

export const quantityOutcome: FieldHook = (inputs) => {
  if (inputs.length !== 2) throw new Error("quantity_outcome takes [quantity, accepted_quantity]");
  let q, a;
  try {
    q = decimalOf(inputs[0]!);
  } catch (err) {
    throw new Error(`quantity: ${(err as Error).message}`);
  }
  try {
    a = decimalOf(inputs[1]!);
  } catch (err) {
    throw new Error(`accepted_quantity: ${(err as Error).message}`);
  }
  if (q.unit !== "" && a.unit !== "" && q.unit !== a.unit) throw new Error(`the accepted quantity is in ${a.unit}, the ordered one in ${q.unit}`);
  if (a.d.sign() === 0) return "none";
  if (a.d.cmp(q.d) >= 0) return "full";
  return "partial";
};

export const roundDecimal: FieldHook = (inputs, args) => {
  if (inputs.length !== 1) throw new Error("round_decimal takes one input");
  if (inputs[0] === null) return undefined;
  let places = 2;
  if (Object.prototype.hasOwnProperty.call(args, "places")) {
    const p = args["places"];
    if (!(p instanceof JsonNumber)) throw new Error("argument places is not a number");
    if (!/^[0-9]+$/.test(p.text) || Number(p.text) > 18) throw new Error("argument places is not an integer from 0 to 18");
    places = Number(p.text);
  }
  return decimalOf(inputs[0]!).d.toFixed(places);
};

export const utcDate: FieldHook = (inputs) => {
  if (inputs.length !== 1) throw new Error("utc_date takes one input");
  const s = inputs[0];
  if (s === null) return undefined;
  if (typeof s !== "string") throw new Error("not an RFC 3339 instant");
  if (!/^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$/.test(s) || Number.isNaN(Date.parse(s))) {
    throw new Error(`${JSON.stringify(s)} is not an RFC 3339 instant`);
  }
  return new Date(Date.parse(s)).toISOString().slice(0, 10);
};

const ZONE = /^(?:UTC|[A-Z][A-Za-z_+-]*(?:\/[A-Za-z0-9_+-]+){1,2})$/;
const zoneFormats = new Map<string, Intl.DateTimeFormat>();

/**
 * local_date: [instant] or [instant, IANA time zone] give the date at that place, YYYY-MM-DD. The zone is the second
 * input when present, else args.zone; with neither the hook fails (a date is never guessed). Intl carries the zone
 * database, as Go's embedded time/tzdata does.
 */
export const localDate: FieldHook = (inputs, args) => {
  if (inputs.length !== 1 && inputs.length !== 2) throw new Error("local_date takes [instant] or [instant, time_zone]");
  const s = inputs[0];
  if (s === null || s === undefined) return undefined;
  if (typeof s !== "string") throw new Error("not an RFC 3339 instant");
  if (!/^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$/.test(s) || Number.isNaN(Date.parse(s))) {
    throw new Error(`${JSON.stringify(s)} is not an RFC 3339 instant`);
  }
  let zone = "";
  const z = inputs.length === 2 ? inputs[1] : null;
  if (z !== null && z !== undefined) {
    if (typeof z !== "string") throw new Error("the time zone is not a string");
    zone = z;
  }
  if (zone === "" && Object.prototype.hasOwnProperty.call(args, "zone")) {
    const a = args["zone"];
    if (typeof a !== "string" || a === "") throw new Error("argument zone is not a non-empty string");
    zone = a;
  }
  if (zone === "") throw new Error("no time zone: the second input is absent and there is no zone argument");
  if (!ZONE.test(zone) || zone === "Local") throw new Error(`${JSON.stringify(zone)} is not an IANA time zone`);
  let f = zoneFormats.get(zone);
  if (!f) {
    try {
      f = new Intl.DateTimeFormat("en-CA", { timeZone: zone, year: "numeric", month: "2-digit", day: "2-digit" });
    } catch {
      throw new Error(`${JSON.stringify(zone)} is not an IANA time zone`);
    }
    zoneFormats.set(zone, f);
  }
  const parts = Object.fromEntries(f.formatToParts(new Date(Date.parse(s))).map((p) => [p.type, p.value]));
  return `${parts["year"]}-${parts["month"]}-${parts["day"]}`;
};

/**
 * order_response_lines: the response answers the order's own lines. Accepted: every order line is a response line, an
 * unanswered one accepted in full, and the outcome is accepted_in_full or conditionally_accepted. Rejected: no lines,
 * outcome rejected.
 */
export const orderResponseLines: PrepareHook = (doc, args) => {
  const orderPath = argString(args, "order_lines", "order.lines");
  const linesPath = argString(args, "lines", "lines");
  const statePath = argString(args, "state", "state");
  const outcomePath = argString(args, "outcome", "outcome");
  if (lookupDotted(doc, linesPath).ok) throw new Error(`${linesPath} is already present: the response lines are the order's own`);
  if (lookupDotted(doc, outcomePath).ok) throw new Error(`${outcomePath} is already present`);
  const state = lookupDotted(doc, statePath).value;
  const order = lookupDotted(doc, orderPath);
  if (!order.ok) throw new Error(`${orderPath} is absent: every order line is needed to answer each one`);
  if (!Array.isArray(order.value)) throw new Error(`${orderPath} is not an array`);
  if (state === "rejected") {
    deleteDotted(doc, orderPath);
    setDotted(doc, outcomePath, "rejected");
    return { doc, consumed: [orderPath] };
  }
  if (state !== "accepted") throw new Error(`${statePath} is ${typeof state === "string" ? state : JSON.stringify(state)}, not accepted or rejected`);
  let full = true;
  const lines: Json[] = order.value.map((e, i) => {
    if (!isObject(e)) throw new Error(`${orderPath}[${i}] is not an object`);
    const line = deepCopy(e);
    const a = line["accepted_quantity"];
    if (a === undefined || a === null) {
      if (!Object.prototype.hasOwnProperty.call(e, "quantity")) throw new Error(`${orderPath}[${i}] has no quantity`);
      line["accepted_quantity"] = deepCopy(e["quantity"]!);
    }
    let outcome: Json | undefined;
    try {
      outcome = quantityOutcome([line["quantity"] ?? null, line["accepted_quantity"]!], {});
    } catch (err) {
      throw new Error(`${orderPath}[${i}]: ${(err as Error).message}`);
    }
    full = full && outcome === "full";
    return line;
  });
  deleteDotted(doc, orderPath);
  setDotted(doc, linesPath, lines);
  setDotted(doc, outcomePath, full ? "accepted_in_full" : "conditionally_accepted");
  return { doc, consumed: [orderPath] };
};

/** number_lines: position 1, 2, 3 ... on every element of args.lines (default lines). */
export const numberLines: PrepareHook = (doc, args) => {
  const p = argString(args, "lines", "lines");
  const raw = lookupDotted(doc, p);
  if (!raw.ok || raw.value === null) return { doc, consumed: [] };
  if (!Array.isArray(raw.value)) throw new Error(`${p} is not an array`);
  raw.value.forEach((e, i) => {
    if (!isObject(e)) throw new Error(`${p}[${i}] is not an object`);
    if (Object.prototype.hasOwnProperty.call(e, "position")) throw new Error(`${p}[${i}] already has a position`);
    e["position"] = new JsonNumber(String(i + 1));
  });
  return { doc, consumed: [] };
};

function scaleOf(v: Json): number {
  if (isObject(v)) v = Object.prototype.hasOwnProperty.call(v, "amount") ? v["amount"]! : (v["value"] ?? null);
  const s = keyText(v) ?? "";
  const i = s.indexOf(".");
  return i >= 0 && !/[eE]/.test(s) ? s.length - i - 1 : 0;
}

/** difference: a - b, in the shape and with the decimals of the inputs; positive_only gives nothing at or below zero. */
export const difference: FieldHook = (inputs, args) => {
  if (inputs.length !== 2) throw new Error("difference takes [a, b]");
  if (inputs[0] === null || inputs[1] === null) return undefined;
  let a, b;
  try {
    a = decimalOf(inputs[0]!);
  } catch (err) {
    throw new Error(`a: ${(err as Error).message}`);
  }
  try {
    b = decimalOf(inputs[1]!);
  } catch (err) {
    throw new Error(`b: ${(err as Error).message}`);
  }
  if (a.unit !== b.unit) throw new Error(`a is in ${JSON.stringify(a.unit)} and b in ${JSON.stringify(b.unit)}`);
  let positiveOnly = false;
  if (Object.prototype.hasOwnProperty.call(args, "positive_only")) {
    const v = args["positive_only"];
    if (typeof v !== "boolean") throw new Error("argument positive_only is not a boolean");
    positiveOnly = v;
  }
  const d = a.d.sub(b.d);
  if (positiveOnly && d.sign() <= 0) return undefined;
  const text = d.toFixed(Math.max(scaleOf(inputs[0]!), scaleOf(inputs[1]!)));
  const first = inputs[0]!;
  if (isObject(first)) {
    const out: JsonObject = Object.prototype.hasOwnProperty.call(first, "amount") ? { amount: text, currency: a.unit } : { value: text, unit: a.unit };
    return out;
  }
  return text;
};

/** if_present: [x] gives args.value when x has a value; [x, v] gives v when x has a value. Never a qualifier alone. */
export const ifPresent: FieldHook = (inputs, args) => {
  if (inputs.length === 2) {
    if (Object.prototype.hasOwnProperty.call(args, "value")) throw new Error("if_present with two inputs writes the second: it takes no value argument");
    return inputs[0] === null || inputs[1] === null ? undefined : inputs[1]!;
  }
  if (inputs.length !== 1) throw new Error("if_present takes [x] with the argument value, or [x, v]");
  const v = argString(args, "value", "");
  if (v === "") throw new Error("if_present needs the argument value");
  return inputs[0] === null ? undefined : v;
};

/** The engine's own hooks, the same as the Go engine's Builtins(). */
export function builtins(): Registry {
  return new Registry()
    .addPrepare("expand_order_lines", expandOrderLines)
    .addField("quantity_outcome", quantityOutcome)
    .addField("round_decimal", roundDecimal)
    .addField("utc_date", utcDate)
    .addField("local_date", localDate)
    .addPrepare("order_response_lines", orderResponseLines)
    .addPrepare("number_lines", numberLines)
    .addField("difference", difference)
    .addField("if_present", ifPresent);
}
