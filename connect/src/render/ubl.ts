// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The UBL 2.1 renderer, the same as the Go one (internal/connectkit/ubl): it writes a UBL template's output as XML
// and never adds, drops or changes a value. Element order follows the template (each template keeps the UBL 2.1
// schema order); "@name" and "#text" are an attribute and the text; Money {amount, currency} and Quantity
// {value, unit} are the value with @currencyID or @unitCode; "cac:TaxTotal#2" is a second cac:TaxTotal. Both
// renderers write fixtures/<case>.xml byte for byte (test/render.test.ts).

import { isObject, JsonNumber, type Json, type JsonObject } from "../mapping/json.ts";
import type { CompiledField, Template } from "../mapping/template.ts";

export const UBL_STANDARD = "ubl-2.1";
export const UBL_DOCUMENTS = ["Order", "OrderResponse", "DespatchAdvice", "ReceiptAdvice", "Invoice", "CreditNote"] as const;

const NS_CAC = "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2";
const NS_CBC = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2";
const ELEMENT = /^(cac|cbc):[A-Z][A-Za-z]*(#[2-9])?$/;
const ATTRIBUTE = /^@[a-zA-Z][A-Za-z]*$/;

type Order = Map<string, string[]>;

const join = (base: string, k: string): string => (base === "" ? k : `${base}/${k}`);

/** The order of every element's children, from the template; refuses a template that is not a UBL rendering. */
export function ublOrder(t: Template): Order {
  if (t.target.standard !== UBL_STANDARD) throw new Error(`template ${t.ref} targets ${JSON.stringify(t.target.standard)}, not ${UBL_STANDARD}`);
  if (!(UBL_DOCUMENTS as readonly string[]).includes(t.target.document)) {
    throw new Error(`template ${t.ref} targets UBL document ${JSON.stringify(t.target.document)}, which is not rendered (${UBL_DOCUMENTS.join(", ")})`);
  }
  const order: Order = new Map();
  const walk = (fs: CompiledField[], scope: string): void => {
    for (const f of fs) {
      if (f.disposition === "unsupported" || !f.target) continue;
      let parent = scope;
      const keys = f.target.split(".");
      keys.forEach((k, i) => {
        const leafOnly = ATTRIBUTE.test(k) || k === "#text";
        if (ELEMENT.test(k)) {
          const kids = order.get(parent) ?? [];
          if (!kids.includes(k)) kids.push(k);
          order.set(parent, kids);
        } else if (!(leafOnly && i === keys.length - 1 && (i > 0 || scope !== "") && !f.each)) {
          throw new Error(`template ${t.ref}: target ${f.target}: ${JSON.stringify(k)} is not a UBL element (cac: or cbc:), or a last @attribute or #text`);
        }
        parent = join(parent, k);
      });
      if (f.each) walk(f._fields ?? [], parent);
    }
  };
  walk(t.fields, "");
  return order;
}

function xmlText(s: string): boolean {
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c < 0x20 && c !== 0x09 && c !== 0x0a && c !== 0x0d) return false;
    if (c === 0xfffe || c === 0xffff) return false;
    if (c >= 0xd800 && c <= 0xdbff) {
      const n = s.charCodeAt(i + 1);
      if (!(n >= 0xdc00 && n <= 0xdfff)) return false;
      i++;
    } else if (c >= 0xdc00 && c <= 0xdfff) return false;
  }
  return true;
}

function text(v: Json | undefined): string | undefined {
  if (typeof v === "string") return xmlText(v) ? v : undefined;
  if (v instanceof JsonNumber) return v.text;
  if (typeof v === "boolean") return v ? "true" : "false";
  return undefined;
}

function valueObject(m: JsonObject): { text: string; attr: [string, string] } | undefined {
  if (Object.keys(m).length !== 2) return undefined;
  const a = text(m["amount"]);
  if (a !== undefined && typeof m["currency"] === "string") return { text: a, attr: ["currencyID", m["currency"]] };
  const v = text(m["value"]);
  if (v !== undefined && typeof m["unit"] === "string") return { text: v, attr: ["unitCode", m["unit"]] };
  return undefined;
}

function escape(s: string, attr: boolean): string {
  let out = "";
  for (const ch of s) {
    if (ch === "&") out += "&amp;";
    else if (ch === "<") out += "&lt;";
    else if (ch === ">") out += "&gt;";
    else if (attr && ch === '"') out += "&quot;";
    else if (attr && (ch === "\t" || ch === "\n")) out += `&#x${ch.charCodeAt(0).toString(16).toUpperCase()};`;
    else if (ch === "\r") out += "&#xD;";
    else out += ch;
  }
  return out;
}

function children(o: Order, m: JsonObject, path: string, depth: number): string {
  const kids = o.get(path) ?? [];
  for (const k of Object.keys(m)) {
    if (k.startsWith("@") || k === "#text") continue;
    if (!kids.includes(k)) throw new Error(`the output has ${k} under ${JSON.stringify(path)}, which the template does not name`);
  }
  let out = "";
  for (const k of kids) {
    if (!Object.prototype.hasOwnProperty.call(m, k)) continue;
    const v = m[k]!;
    for (const item of Array.isArray(v) ? v : [v]) out += element(o, k, item, join(path, k), depth);
  }
  return out;
}

function element(o: Order, key: string, v: Json, path: string, depth: number): string {
  const name = key.includes("#") ? key.slice(0, key.indexOf("#")) : key;
  const indent = "  ".repeat(depth);
  const attrs: [string, string][] = [];
  let body = "";
  let txt = "";
  let hasText = false;
  if (Array.isArray(v)) throw new Error(`${path} is an array of arrays`);
  if (isObject(v)) {
    const vo = valueObject(v);
    if (vo) {
      txt = vo.text;
      hasText = true;
      attrs.push(vo.attr);
    } else {
      for (const k of Object.keys(v).sort()) {
        if (k !== "#text" && !k.startsWith("@")) continue;
        const s = text(v[k]);
        if (s === undefined) throw new Error(`${path}/${k} is not text XML can carry`);
        if (k === "#text") {
          txt = s;
          hasText = true;
        } else attrs.push([k.slice(1), s]);
      }
      body = children(o, v, path, depth + 1);
    }
  } else {
    const s = text(v);
    if (s === undefined) throw new Error(`${path} is not text XML can carry`);
    txt = s;
    hasText = true;
  }
  if (body !== "" && hasText) throw new Error(`${path} has both text and child elements`);
  if (body === "" && !hasText) {
    if (attrs.length > 0) throw new Error(`${path} has attributes and no value: the template writes a qualifier without what it qualifies`);
    return "";
  }
  const open = indent + "<" + name + attrs.map(([n, a]) => ` ${n}="${escape(a, true)}"`).join("");
  return body !== "" ? `${open}>\n${body}${indent}</${name}>\n` : `${open}>${escape(txt, false)}</${name}>\n`;
}

/** The XML of a UBL template's output (the mapping engine's result output). */
export function renderUBL(t: Template, output: JsonObject): string {
  const o = ublOrder(t);
  const doc = t.target.document;
  return (
    `<?xml version="1.0" encoding="UTF-8"?>\n` +
    `<${doc} xmlns="urn:oasis:names:specification:ubl:schema:xsd:${doc}-2" xmlns:cac="${NS_CAC}" xmlns:cbc="${NS_CBC}">\n` +
    children(o, output, "", 1) +
    `</${doc}>\n`
  );
}
