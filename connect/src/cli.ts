#!/usr/bin/env node
// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// tubebe-connect: the connector SDK's command line.
//
//   tubebe-connect init <system> [--dir <path>] [--system-type erp|wms|pos|ecommerce|tms|other] [--force]
//       scaffolds an adapter against the published adapter contract: the adapter, a draft capability manifest, one
//       template with a fixture (so `test` passes at once) and a test.
//   tubebe-connect test [templates-dir]
//       runs every template's fixtures (default ./templates) and prints the coverage and certification reports.
//   tubebe-connect manifest [manifest.json]
//       checks a capability manifest against the catalogue's rules and prints the catalogue file it belongs in.
//   tubebe-connect render <template.json> <input.json> [--profile <profile.json>] [--allow-partial]
//       maps a rendering input with a UBL 2.1 template and prints the XML (a refusal prints every reason).
//
// Nothing here talks to Tubebe or to the external system.

import { existsSync, mkdirSync, readFileSync, realpathSync, writeFileSync } from "node:fs";
import { dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

import { Engine, RefusedError } from "./mapping/engine.ts";
import { passed, runDir } from "./mapping/fixtures.ts";
import { parseJSON } from "./mapping/json.ts";
import { renderUBL } from "./render/ubl.ts";
import { MANIFEST_FORMAT, SYSTEM_TYPES, validateManifest, type Manifest } from "./manifest.ts";

const SYSTEM = /^[a-z][a-z0-9-]{1,39}$/;
const here = dirname(fileURLToPath(import.meta.url));

export interface InitOptions {
  system: string;
  dir: string;
  systemType?: (typeof SYSTEM_TYPES)[number];
  force?: boolean;
  /** Today, YYYY-MM-DD (tests). */
  today?: string;
}

function className(system: string): string {
  return system.split("-").map((p) => p.charAt(0).toUpperCase() + p.slice(1)).join("") + "Adapter";
}

/** The files `init` writes, by path relative to the connector's directory. */
export function scaffold(o: InitOptions): Record<string, string> {
  if (!SYSTEM.test(o.system)) throw new Error(`the system name ${JSON.stringify(o.system)} is not 2 to 40 of a-z, 0-9 and -, starting with a letter (it is the connector's permanent name)`);
  const systemType = o.systemType ?? "erp";
  if (!SYSTEM_TYPES.includes(systemType)) throw new Error(`--system-type is one of ${SYSTEM_TYPES.join(", ")}`);
  const today = o.today ?? new Date().toISOString().slice(0, 10);
  const target = resolve(o.dir);
  const pkgRoot = resolve(here, "..");
  const inRepo = !relative(resolve(pkgRoot, "..", ".."), target).startsWith("..");
  const own = (JSON.parse(readFileSync(resolve(pkgRoot, "package.json"), "utf8")) as { version: string }).version;
  const dep = inRepo ? `file:${relative(target, pkgRoot).split(sep).join("/")}` : `^${own}`;
  const cls = className(o.system);
  const manifest: Manifest = {
    format: MANIFEST_FORMAT,
    connector: o.system,
    version: "0.1.0",
    display_name: o.system,
    vendor: "TODO: the external system's vendor",
    system_type: systemType,
    description: "TODO: what this connector does, in one or two sentences.",
    hosting: "customer_installed",
    publisher: "TODO: who publishes it",
    assurance: "tested_by_tubebe",
    environments: ["sandbox"],
    released_at: today,
    deprecated_at: null,
    expires_at: null,
    successor: null,
    documents: [{ document: "order", direction: "outbound", template: `${o.system}/order/out@0.1.0`, triggers: ["order.created"], roles: ["supplier"] }],
    features: {},
    refused: [],
    limits: {},
    docs_url: null,
  };
  const template = {
    format: "tubebe.mapping/1",
    id: `${o.system}/order/out`,
    version: "0.1.0",
    title: "A Tubebe order as the external system's order (a starting point: map every field your system takes)",
    canonical: { document: "order", triggers: ["order.created"] },
    target: { standard: o.system, document: "Order" },
    document_number: "number",
    ignore: [{ path: "object", reason: "always order" }],
    fields: [
      { target: "reference", disposition: "mapped", source: "id", required: true, class: "C2" },
      { target: "po_number", disposition: "mapped", source: "number", class: "C2" },
      { target: "currency", disposition: "mapped", source: "currency", required: true, class: "C2" },
      { target: "lines", each: "lines", required: true, fields: [
        { target: "line", disposition: "mapped", source: "line_id", required: true, class: "C2" },
        { target: "product", disposition: "mapped", source: "product_id", required: true, class: "C2" },
        { target: "qty", disposition: "mapped", source: "quantity.value", required: true, class: "C2" },
        { target: "uom", disposition: "mapped", source: "quantity.unit", required: true, class: "C2" },
        { source: "note", disposition: "unsupported", reason: "TODO: the system's order lines have no note (or map it)" },
      ] },
    ],
  };
  const fixture = {
    description: "A two-line order, mapped field by field.",
    input: { object: "order", id: "ord_00000000000000000000000000", number: "PO-1001", currency: "KES",
      lines: [{ line_id: "1", product_id: "prd_00000000000000000000000000", quantity: { value: "12", unit: "EA" } },
        { line_id: "2", product_id: "prd_00000000000000000000000001", quantity: { value: "2.5", unit: "KGM" } }] },
    expect: { output: { reference: "ord_00000000000000000000000000", po_number: "PO-1001", currency: "KES",
      lines: [{ line: "1", product: "prd_00000000000000000000000000", qty: "12", uom: "EA" },
        { line: "2", product: "prd_00000000000000000000000001", qty: "2.5", uom: "KGM" }] } },
  };
  const tdir = `templates/${o.system}/order/out/0.1.0`;
  const json = (v: unknown) => `${JSON.stringify(v, null, 2)}\n`;
  return {
    "package.json": json({
      name: `tubebe-connector-${o.system}`, version: "0.1.0", private: true, type: "module", engines: { node: ">=24.0" },
      scripts: { test: "node --test \"test/*.test.ts\"", "test:templates": "tubebe-connect test templates", manifest: "tubebe-connect manifest manifest.json" },
      dependencies: { "@tubebe/connect": dep },
    }),
    "manifest.json": json(manifest),
    [`${tdir}/template.json`]: json(template),
    [`${tdir}/fixtures/two-lines.json`]: json(fixture),
    "src/adapter.ts": `// The ${o.system} adapter: the published adapter contract of @tubebe/connect. Keep system-specific code here and the
// field mappings in templates/ (tubebe.mapping/1, tested by their fixtures).

import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

import { MappingRuntime, idempotencyKey, problem, type Adapter, type AdapterIdentity, type ApplyOutcome, type Capabilities,
  type DocumentType, type InboundRecord, type PullCursor, type RunContext, type TubebeEvent } from "@tubebe/connect";

const SYSTEM = ${JSON.stringify(o.system)};

export class ${cls} implements Adapter {
  readonly system = SYSTEM;
  readonly store: string;
  readonly mapping = MappingRuntime.fromDir(fileURLToPath(new URL("../templates", import.meta.url)));

  /** store: the external account's stable identity (a site URL and company, a database), for idempotency keys. */
  constructor(store: string) {
    this.store = store;
  }

  async connect(): Promise<AdapterIdentity> {
    // TODO: call the system with its credentials (from the environment, never a file) and return its account.
    return { system: SYSTEM, account: this.store, display: this.store };
  }

  capabilities(): Capabilities {
    return JSON.parse(readFileSync(new URL("../manifest.json", import.meta.url), "utf8")) as Capabilities;
  }

  async health(): Promise<{ ok: boolean; detail: string }> {
    return { ok: true, detail: "TODO: ask the system who the integration user is" };
  }

  handles(eventType: string): boolean {
    return eventType === "order.created";
  }

  async applyEvent(event: TubebeEvent, run: RunContext): Promise<ApplyOutcome> {
    const order = (event.data as { object: Record<string, unknown> }).object;
    const mapped = this.mapping.map(\`\${SYSTEM}/order/out@0.1.0\`, JSON.stringify(order), { allowPartial: run.allowPartial });
    const key = idempotencyKey(SYSTEM, this.store, \`order:\${String(order["id"])}\`, "create");
    if (run.findWrite(key)) return { state: "skipped", note: "already written" };
    // TODO: write mapped.output to the system, then: run.recordWrite(key, "<the system's record>");
    void mapped;
    throw problem("other", "TODO: write the order to the system", { stage: "deliver" });
  }

  describeEvent(event: TubebeEvent): { document_type: DocumentType; document_number?: string; related: string[] } {
    const o = (event.data as { object: { id?: string; number?: string } }).object;
    return { document_type: "order", ...(o.number ? { document_number: o.number } : {}), related: o.id ? [o.id] : [] };
  }

  pullKinds(): string[] {
    return [];
  }

  async pull(_kind: string, _since: PullCursor | undefined, _limit: number): Promise<InboundRecord[]> {
    return [];
  }

  async applyRecord(_record: InboundRecord, _run: RunContext): Promise<ApplyOutcome> {
    return { state: "skipped" };
  }

  documentTypeOf(_kind: string): DocumentType {
    return "other";
  }
}
`,
    "test/adapter.test.ts": `import assert from "node:assert/strict";
import { test } from "node:test";
import { fileURLToPath } from "node:url";

import { passed, runDir, validateManifest } from "@tubebe/connect";

test("every template's fixtures pass", () => {
  for (const r of runDir(fileURLToPath(new URL("../templates", import.meta.url)))) assert.ok(passed(r), \`\${r.dir}: \${r.failures.join("\\n")}\`);
});

test("the capability manifest follows the catalogue's rules", async () => {
  const { default: manifest } = await import("../manifest.json", { with: { type: "json" } });
  assert.deepEqual(validateManifest(manifest), []);
});
`,
    "README.md": `# ${o.system} connector

Scaffolded by \`tubebe-connect init ${o.system}\` against the published adapter contract of \`@tubebe/connect\`.

- \`src/adapter.ts\`: the adapter (connect, capabilities, health; Tubebe events to the system; the system's records
  to Tubebe). Credentials come from the environment, never from a file.
- \`templates/\`: the field mappings, one directory per template version, each with fixtures (its tests). A
  populated field no template declares is refused, never dropped.
- \`manifest.json\`: the capability manifest. \`tubebe-connect manifest manifest.json\` checks it and names the
  catalogue file it becomes in the release's pull request.

\`\`\`bash
npm install
npm test                      # fixtures and the manifest
npx tubebe-connect test templates
\`\`\`

Run it only where the connector kit is on for the organisation (the sandbox): the runner checks this on every pass
and stops otherwise.
`,
  };
}

/** Writes the scaffold; refuses to overwrite a file unless force. Returns the paths written. */
export function init(o: InitOptions): string[] {
  const files = scaffold(o);
  const written: string[] = [];
  for (const [rel, body] of Object.entries(files)) {
    const p = join(o.dir, rel);
    if (existsSync(p) && !o.force) throw new Error(`${p} exists: pass --force to overwrite`);
  }
  for (const [rel, body] of Object.entries(files)) {
    const p = join(o.dir, rel);
    mkdirSync(dirname(p), { recursive: true });
    writeFileSync(p, body);
    written.push(rel);
  }
  return written;
}

function arg(argv: string[], name: string): string | undefined {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : undefined;
}

export function main(argv: string[], out: (s: string) => void = console.log): number {
  const [cmd, first] = argv;
  try {
    if (cmd === "init" && first) {
      const dir = arg(argv, "--dir") ?? first;
      const st = arg(argv, "--system-type") as InitOptions["systemType"];
      const files = init({ system: first, dir, ...(st ? { systemType: st } : {}), force: argv.includes("--force") });
      out(`wrote ${files.length} files in ${dir}:\n${files.map((f) => `  ${f}`).join("\n")}\nnext: npm install && npm test`);
      return 0;
    }
    if (cmd === "test") {
      const reports = runDir(resolve(first ?? "templates"));
      let ok = true;
      for (const r of reports) {
        const good = passed(r);
        ok &&= good;
        out(`${good ? "ok  " : "FAIL"} ${r.template ?? r.dir} (${r.fixtures.length} fixtures)`);
        for (const f of r.failures) out(`     ${f}`);
        if (r.certification) out(`     certifiable for ${r.certification.document}: ${r.certification.certifiable ? "yes" : `no (${r.certification.missing.join(", ") || r.certification.note})`}`);
      }
      if (reports.length === 0) {
        out("no templates found");
        return 1;
      }
      return ok ? 0 : 1;
    }
    if (cmd === "render" && first && argv[2] && !argv[2].startsWith("--")) {
      const e = new Engine();
      const t = e.load(readFileSync(resolve(first), "utf8"));
      const input = parseJSON(readFileSync(resolve(argv[2]), "utf8"));
      if (input === null || typeof input !== "object" || Array.isArray(input)) throw new Error("the input is not a JSON object");
      const profileFile = arg(argv, "--profile");
      const profile = profileFile ? (JSON.parse(readFileSync(resolve(profileFile), "utf8")) as { code_lists?: Record<string, Record<string, string>> }) : undefined;
      try {
        const res = e.run(t, input as never, { allowPartial: argv.includes("--allow-partial"), ...(profile ? { profile } : {}) });
        out(renderUBL(t, res.output).replace(/\n$/, ""));
        if (res.dropped_fields.length > 0) out(`<!-- dropped under allow_partial: ${res.dropped_fields.join(", ")} -->`);
        return 0;
      } catch (err) {
        if (!(err instanceof RefusedError)) throw err;
        for (const r of err.refusals) out(`${r.field}: ${r.code}${r.critical ? " (compliance-critical)" : ""}: ${r.detail}`);
        return 1;
      }
    }
    if (cmd === "manifest") {
      const file = resolve(first ?? "manifest.json");
      const m = JSON.parse(readFileSync(file, "utf8")) as Manifest;
      const problems = validateManifest(m);
      for (const p of problems) out(`${p.field}: ${p.code}${p.detail ? ` (${p.detail})` : ""}`);
      if (problems.length > 0) return 1;
      out(`valid: Tubebe lists it in the connector catalogue as ${m.connector}/${m.version}.json when the connector is released`);
      return 0;
    }
  } catch (err) {
    out(`tubebe-connect: ${(err as Error).message}`);
    return 1;
  }
  out("usage: tubebe-connect init <system> [--dir <path>] [--system-type <type>] [--force] | test [templates-dir] | manifest [file] | render <template.json> <input.json> [--profile <file>] [--allow-partial]");
  return 2;
}

// Run as a command: directly, or through the bin link npm makes (node_modules/.bin/tubebe-connect is a symlink, so
// both paths are compared after resolving links).
const real = (p: string): string => { try { return realpathSync(p); } catch { return p; } };
if (process.argv[1] && real(resolve(process.argv[1])) === real(fileURLToPath(import.meta.url))) process.exitCode = main(process.argv.slice(2));
