// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// JSON with numbers kept as written, as the Go engine does (json.Number): "2" is not "2.00", and a 20-digit quantity
// is never rounded through a float. parseJSON turns every number into a JsonNumber holding its source text;
// stringifyJSON writes objects with their keys sorted (the Go encoder's order), so the same template and input always
// give byte-identical output in both runtimes.

/** A JSON number as written in its source. */
export class JsonNumber {
  readonly text: string;
  constructor(text: string) {
    if (!/^-?(0|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?$/.test(text)) throw new Error(`${JSON.stringify(text)} is not a JSON number`);
    this.text = text;
  }
  toString(): string {
    return this.text;
  }
  toJSON(): string {
    return this.text;
  }
}

/** A decoded JSON value: objects are plain records, numbers JsonNumber. */
export type Json = null | boolean | string | JsonNumber | Json[] | { [key: string]: Json };
export type JsonObject = { [key: string]: Json };

interface ReviverContext {
  source?: string;
}

/** Parses JSON text, keeping every number's text (JSON.parse source text access, Node 21 and later). */
export function parseJSON(text: string): Json {
  return JSON.parse(text, function (this: unknown, _key: string, value: unknown, context?: ReviverContext) {
    if (typeof value === "number") {
      if (!context || typeof context.source !== "string") throw new Error("this runtime does not give JSON number sources (Node 21 or later is needed)");
      return new JsonNumber(context.source);
    }
    return value;
  } as (key: string, value: unknown) => unknown) as Json;
}

/** Converts a value decoded elsewhere (plain JS numbers) into Json; a non-finite number is refused. */
export function toJson(v: unknown): Json {
  if (v === null || v === undefined) return null;
  if (v instanceof JsonNumber) return v;
  switch (typeof v) {
    case "boolean":
    case "string":
      return v;
    case "number":
      if (!Number.isFinite(v)) throw new Error(`${v} is not a JSON number`);
      return new JsonNumber(String(v));
    case "bigint":
      return new JsonNumber(v.toString());
    case "object":
      if (Array.isArray(v)) return v.map(toJson);
      return Object.fromEntries(Object.entries(v as Record<string, unknown>).filter(([, x]) => x !== undefined).map(([k, x]) => [k, toJson(x)]));
  }
  throw new Error(`a ${typeof v} is not JSON`);
}

export function isObject(v: Json | undefined): v is JsonObject {
  return typeof v === "object" && v !== null && !Array.isArray(v) && !(v instanceof JsonNumber);
}

/** JSON text with sorted object keys and numbers as written. */
export function stringifyJSON(v: Json): string {
  if (v === null) return "null";
  if (v instanceof JsonNumber) return v.text;
  if (typeof v === "string" || typeof v === "boolean") return JSON.stringify(v);
  if (Array.isArray(v)) return `[${v.map(stringifyJSON).join(",")}]`;
  const keys = Object.keys(v).sort();
  return `{${keys.map((k) => `${JSON.stringify(k)}:${stringifyJSON(v[k] as Json)}`).join(",")}}`;
}

export function deepCopy<T extends Json>(v: T): T {
  if (Array.isArray(v)) return v.map((e) => deepCopy(e)) as T;
  if (isObject(v)) return Object.fromEntries(Object.entries(v).map(([k, e]) => [k, deepCopy(e)])) as T;
  return v;
}
