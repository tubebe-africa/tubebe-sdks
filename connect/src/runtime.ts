// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// A connector's templates at run time: loaded from its template tree (the fixture runner's layout), each one only
// after its fixtures pass, and found by its exact reference (a running connection never resolves @latest). A refused
// message becomes an IntegrationProblem, so the runner files it as an integration exception naming the template, the
// field and the document, and nothing is ever dropped silently.

import { readFileSync } from "node:fs";
import { join } from "node:path";

import { IntegrationProblem, type ExceptionCode, type ProblemDetail } from "./errors.ts";
import { Engine, RefusedError, type Options, type Result } from "./mapping/engine.ts";
import { passed, runDir, TEMPLATE_FILE } from "./mapping/fixtures.ts";
import type { JsonObject } from "./mapping/json.ts";
import type { Template } from "./mapping/template.ts";

/** Which integration exception a refusal is filed under. */
function exceptionCode(code: string, field: string): ExceptionCode {
  switch (code) {
    case "unsupported_field":
    case "undeclared_field":
      return "unsupported_field";
    case "unmapped_code":
      return /(^|[._:])(unit|uom|unit_code)([.[]|$)/i.test(field) ? "unmapped_unit" : "other";
  }
  return "other";
}

export class MappingRuntime {
  readonly engine: Engine;
  readonly #byRef = new Map<string, Template>();

  constructor(engine = new Engine()) {
    this.engine = engine;
  }

  /** Loads every template under root whose fixtures pass; a failing one throws with every failure listed. */
  static fromDir(root: string, engine = new Engine()): MappingRuntime {
    const rt = new MappingRuntime(engine);
    const reports = runDir(root, engine);
    const bad = reports.filter((r) => !passed(r));
    if (bad.length > 0) throw new Error(`templates failed their fixtures:\n${bad.map((r) => `${r.dir}: ${r.failures.join("; ")}`).join("\n")}`);
    for (const r of reports) rt.add(engine.load(readFileSync(join(root, r.dir, TEMPLATE_FILE), "utf8")));
    return rt;
  }

  add(t: Template): void {
    if (this.#byRef.has(t.ref)) throw new Error(`template ${t.ref} is loaded twice`);
    this.#byRef.set(t.ref, t);
  }

  /** The template of an exact reference, name@version. */
  get(ref: string): Template {
    if (ref.endsWith("@latest")) throw new Error(`${ref}: @latest is resolved only when a connection is created or upgraded; a running connection names an exact version`);
    const t = this.#byRef.get(ref);
    if (!t) throw new Error(`no template ${ref} is loaded`);
    return t;
  }

  refs(): string[] {
    return [...this.#byRef.keys()].sort();
  }

  /** Maps a document with the template ref; a refusal throws an IntegrationProblem (stage map). */
  map(ref: string, doc: JsonObject | string, options: Options = {}): Result {
    try {
      return this.engine.run(this.get(ref), doc, options);
    } catch (err) {
      if (!(err instanceof RefusedError)) throw err;
      const problems: ProblemDetail[] = err.refusals.map((r) => ({
        code: exceptionCode(r.code, r.field),
        stage: "map",
        source: "connection",
        field: r.field,
        sourceCode: r.code,
        detail: `${r.template}${r.document ? ` (document ${r.document})` : ""}: ${r.field} ${r.code}: ${r.detail}`.slice(0, 1000),
      }));
      throw new IntegrationProblem(problems);
    }
  }
}
