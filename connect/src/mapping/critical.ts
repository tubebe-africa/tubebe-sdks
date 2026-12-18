// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The compliance-critical concepts (the Go engine's critical.go): a value is critical when the tokens of any segment of
// its path contain every token of one entry. Tokens come from snake_case, kebab-case and camelCase names with any
// namespace prefix removed (cbc:DocumentCurrencyCode gives document, currency, code), so the same list recognises
// canonical names and external ones, in both directions.

import type { Seg } from "./path.ts";

const CONCEPTS: { concept: string; tokens: string[] }[] = [
  { concept: "kra_pin", tokens: ["kra"] },
  { concept: "kra_pin", tokens: ["krapin"] },
  { concept: "vat_registration", tokens: ["vat"] },
  { concept: "tax", tokens: ["tax"] },
  { concept: "tax", tokens: ["taxes"] },
  { concept: "etims", tokens: ["etims"] },
  { concept: "etims", tokens: ["sdc"] },
  { concept: "etims", tokens: ["mrc"] },
  { concept: "etims", tokens: ["rcpt"] },
  { concept: "etims", tokens: ["intrl"] },
  { concept: "etims", tokens: ["invc"] },
  { concept: "etims", tokens: ["receipt", "number"] },
  { concept: "etims", tokens: ["receipt", "signature"] },
  { concept: "etims", tokens: ["internal", "data"] },
  { concept: "etims", tokens: ["invoice", "sequence"] },
  { concept: "etims", tokens: ["control", "unit"] },
  { concept: "currency", tokens: ["currency"] },
  { concept: "credit_note", tokens: ["credit", "note"] },
  { concept: "credit_note", tokens: ["credit", "reason"] },
  { concept: "credit_note", tokens: ["billing", "reference"] },
  { concept: "batch", tokens: ["batch"] },
  { concept: "batch", tokens: ["lot"] },
  { concept: "expiry", tokens: ["expiry"] },
  { concept: "expiry", tokens: ["expiration"] },
  { concept: "serial", tokens: ["serial"] },
  { concept: "gtin", tokens: ["gtin"] },
  { concept: "gtin", tokens: ["ean"] },
  { concept: "gtin", tokens: ["upc"] },
  { concept: "gtin", tokens: ["barcode"] },
  { concept: "quantity", tokens: ["quantity"] },
  { concept: "quantity", tokens: ["qty"] },
];

const LETTER_OR_DIGIT = /[\p{L}\p{Nd}]/u;
const UPPER = /\p{Lu}/u;
const LOWER = /\p{Ll}/u;
const DIGIT = /\p{Nd}/u;

/** Splits a name into lower-case words: namespace prefixes dropped, breaks at non-alphanumerics and camelCase. */
export function tokens(name: string): string[] {
  const i = name.lastIndexOf(":");
  if (i >= 0) name = name.slice(i + 1);
  const rs = [...name];
  const out: string[] = [];
  let cur: string[] = [];
  const flush = () => {
    if (cur.length > 0) {
      out.push(cur.join("").toLowerCase());
      cur = [];
    }
  };
  rs.forEach((r, idx) => {
    if (!LETTER_OR_DIGIT.test(r)) {
      flush();
      return;
    }
    if (UPPER.test(r) && cur.length > 0) {
      const prev = cur[cur.length - 1]!;
      const next = rs[idx + 1];
      const nextLower = next !== undefined && LOWER.test(next);
      if (LOWER.test(prev) || DIGIT.test(prev) || (UPPER.test(prev) && nextLower)) flush();
    }
    cur.push(r);
  });
  flush();
  return out;
}

export function criticalName(name: string): string | undefined {
  if (name === "" || name.includes("*")) return undefined;
  const have = new Set(tokens(name));
  for (const c of CONCEPTS) if (c.tokens.every((t) => have.has(t))) return c.concept;
  return undefined;
}

export function criticalSegs(segs: Seg[]): string | undefined {
  for (const s of segs) {
    const c = criticalName(s.key);
    if (c) return c;
  }
  return undefined;
}

/** Whether a path (keys separated by dots, [] allowed) names a compliance-critical value, and which concept. */
export function isCritical(path: string): string | undefined {
  for (const part of path.split(".")) {
    const c = criticalName(part.endsWith("[]") ? part.slice(0, -2) : part);
    if (c) return c;
  }
  return undefined;
}

/**
 * The canonical fields a template must carry to be certified for a canonical document, as the Go engine's table
 * (settled with the UBL renderings: both KRA PINs on invoices and credit notes, the damaged quantity on a receipt
 * advice, the credited invoice's number on a credit note). A document without an entry is not certifiable until one
 * is added.
 */
export const CERTIFICATION_CRITICAL: Record<string, string[]> = {
  order: ["currency", "lines[].quantity"],
  order_response: ["lines[].accepted_quantity"],
  despatch_advice: ["lines[].quantity", "lines[].gtin", "lines[].batch", "lines[].expiry_date"],
  receipt_advice: ["lines[].received_quantity", "lines[].damaged_quantity", "lines[].batch"],
  invoice: ["currency", "tax_total", "tax_breakdown", "lines[].quantity", "lines[].tax_amount", "etims", "seller.kra_pin", "buyer.kra_pin"],
  credit_note: ["currency", "tax_total", "tax_breakdown", "lines[].quantity", "lines[].tax_amount", "etims", "seller.kra_pin", "buyer.kra_pin", "credit_note_for", "credited_invoice.number", "credit_reason_code"],
  product: ["gtin", "tax_code"],
};

/** Whether a carried canonical path covers a required one: the same path, a part of it, or the whole it is part of. */
export function carries(carried: string, required: string): boolean {
  if (carried === required) return true;
  return [".", "["].some((sep) => carried.startsWith(required + sep) || required.startsWith(carried + sep));
}
