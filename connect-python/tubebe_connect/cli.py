# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""tubebe-connect (Python): ``init <system>`` scaffolds an adapter against the published adapter contract, ``test``
runs a template tree's fixtures with the coverage and certification reports, ``manifest`` checks a capability
manifest. Nothing here talks to Tubebe or to the external system."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date
from typing import Callable

from .fixtures import run_dir
from .manifest import FORMAT, SYSTEM_TYPES, validate

_SYSTEM = re.compile(r"[a-z][a-z0-9-]{1,39}")


def scaffold(system: str, system_type: str = "erp", today: str | None = None) -> dict[str, str]:
    if not _SYSTEM.fullmatch(system):
        raise ValueError(f"the system name {system!r} is not 2 to 40 of a-z, 0-9 and -, starting with a letter (it is the connector's permanent name)")
    if system_type not in SYSTEM_TYPES:
        raise ValueError(f"--system-type is one of {', '.join(SYSTEM_TYPES)}")
    today = today or date.today().isoformat()
    module = system.replace("-", "_")
    manifest = {"format": FORMAT, "connector": system, "version": "0.1.0", "display_name": system, "vendor": "TODO: the external system's vendor",
                "system_type": system_type, "description": "TODO: what this connector does, in one or two sentences.", "hosting": "customer_installed",
                "publisher": "TODO: who publishes it", "assurance": "tested_by_tubebe", "environments": ["sandbox"], "released_at": today,
                "deprecated_at": None, "expires_at": None, "successor": None,
                "documents": [{"document": "order", "direction": "outbound", "template": f"{system}/order/out@0.1.0", "triggers": ["order.created"], "roles": ["supplier"]}],
                "features": {}, "refused": [], "limits": {}, "docs_url": None}
    template = {"format": "tubebe.mapping/1", "id": f"{system}/order/out", "version": "0.1.0",
                "title": "A Tubebe order as the external system's order (a starting point: map every field your system takes)",
                "canonical": {"document": "order", "triggers": ["order.created"]}, "target": {"standard": system, "document": "Order"},
                "document_number": "number", "ignore": [{"path": "object", "reason": "always order"}],
                "fields": [{"target": "reference", "disposition": "mapped", "source": "id", "required": True, "class": "C2"},
                           {"target": "po_number", "disposition": "mapped", "source": "number", "class": "C2"},
                           {"target": "currency", "disposition": "mapped", "source": "currency", "required": True, "class": "C2"},
                           {"target": "lines", "each": "lines", "required": True, "fields": [
                               {"target": "line", "disposition": "mapped", "source": "line_id", "required": True, "class": "C2"},
                               {"target": "product", "disposition": "mapped", "source": "product_id", "required": True, "class": "C2"},
                               {"target": "qty", "disposition": "mapped", "source": "quantity.value", "required": True, "class": "C2"},
                               {"target": "uom", "disposition": "mapped", "source": "quantity.unit", "required": True, "class": "C2"},
                               {"source": "note", "disposition": "unsupported", "reason": "TODO: the system's order lines have no note (or map it)"}]}]}
    fixture = {"description": "A two-line order, mapped field by field.",
               "input": {"object": "order", "id": "ord_00000000000000000000000000", "number": "PO-1001", "currency": "KES",
                         "lines": [{"line_id": "1", "product_id": "prd_00000000000000000000000000", "quantity": {"value": "12", "unit": "EA"}}]},
               "expect": {"output": {"reference": "ord_00000000000000000000000000", "po_number": "PO-1001", "currency": "KES",
                                     "lines": [{"line": "1", "product": "prd_00000000000000000000000000", "qty": "12", "uom": "EA"}]}}}
    j = lambda v: json.dumps(v, indent=2) + "\n"  # noqa: E731
    tdir = f"templates/{system}/order/out/0.1.0"
    return {
        "manifest.json": j(manifest),
        f"{tdir}/template.json": j(template),
        f"{tdir}/fixtures/one-line.json": j(fixture),
        f"{module}_connector.py": f'''"""The {system} adapter: the published adapter contract of tubebe-connect. Field mappings live in templates/."""

import json
import os

from tubebe_connect import MappingRuntime, idempotency_key, problem

SYSTEM = "{system}"
HERE = os.path.dirname(__file__)


class Adapter:
    system = SYSTEM

    def __init__(self, store: str) -> None:
        self.store = store  # the external account's stable identity, for idempotency keys
        self.mapping = MappingRuntime.from_dir(os.path.join(HERE, "templates"))

    def connect(self) -> dict:
        # TODO: call the system with its credentials (from the environment, never a file).
        return {{"system": SYSTEM, "account": self.store, "display": self.store}}

    def capabilities(self) -> dict:
        with open(os.path.join(HERE, "manifest.json"), encoding="utf-8") as fh:
            return json.load(fh)

    def health(self) -> dict:
        return {{"ok": True, "detail": "TODO: ask the system who the integration user is"}}

    def handles(self, event_type: str) -> bool:
        return event_type == "order.created"

    def apply_event(self, event: dict, run) -> dict:
        order = event["data"]["object"]
        mapped = self.mapping.map(f"{{SYSTEM}}/order/out@0.1.0", json.dumps(order), allow_partial=run.allow_partial)
        key = idempotency_key(SYSTEM, self.store, f"order:{{order['id']}}", "create")
        if run.find_write(key):
            return {{"state": "skipped", "note": "already written"}}
        # TODO: write mapped.output to the system, then run.record_write(key, "<the system's record>").
        raise problem("other", "TODO: write the order to the system", stage="deliver")

    def describe_event(self, event: dict) -> dict:
        o = event["data"]["object"]
        return {{"document_type": "order", "document_number": o.get("number"), "related": [o["id"]] if o.get("id") else []}}

    def pull_kinds(self) -> list:
        return []

    def pull(self, kind, since, limit):
        return []

    def apply_record(self, record, run) -> dict:
        return {{"state": "skipped"}}

    def document_type_of(self, kind: str) -> str:
        return "other"
''',
        "tests/test_templates.py": '''import json
import os
import unittest

from tubebe_connect import run_dir, validate_manifest

HERE = os.path.dirname(__file__)


class Templates(unittest.TestCase):
    def test_fixtures(self) -> None:
        for r in run_dir(os.path.join(HERE, "..", "templates")):
            self.assertTrue(r.passed, f"{r.dir}: " + "\\n".join(r.failures))

    def test_manifest(self) -> None:
        with open(os.path.join(HERE, "..", "manifest.json"), encoding="utf-8") as fh:
            self.assertEqual(validate_manifest(json.load(fh)), [])
''',
        "README.md": f"# {system} connector\n\nScaffolded by `tubebe-connect init {system}`: the adapter (`{module}_connector.py`), its templates "
                     "(`templates/`, each with fixtures) and its capability manifest (`manifest.json`).\n\n"
                     "```bash\npip install tubebe-connect\npython -m unittest discover tests\ntubebe-connect test templates\n"
                     "tubebe-connect manifest manifest.json\n```\n",
    }


def init(system: str, directory: str, system_type: str = "erp", force: bool = False) -> list[str]:
    files = scaffold(system, system_type)
    for rel in files:
        if os.path.exists(os.path.join(directory, rel)) and not force:
            raise FileExistsError(f"{os.path.join(directory, rel)} exists: pass --force to overwrite")
    for rel, body in files.items():
        p = os.path.join(directory, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(body)
    return list(files)


def main(argv: list[str] | None = None, out: Callable[[str], None] = print) -> int:
    ap = argparse.ArgumentParser(prog="tubebe-connect")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_init = sub.add_parser("init")
    p_init.add_argument("system")
    p_init.add_argument("--dir")
    p_init.add_argument("--system-type", default="erp")
    p_init.add_argument("--force", action="store_true")
    p_test = sub.add_parser("test")
    p_test.add_argument("templates", nargs="?", default="templates")
    p_man = sub.add_parser("manifest")
    p_man.add_argument("file", nargs="?", default="manifest.json")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "init":
            files = init(a.system, a.dir or a.system, a.system_type, a.force)
            out(f"wrote {len(files)} files in {a.dir or a.system}")
            return 0
        if a.cmd == "test":
            reports = run_dir(os.path.abspath(a.templates))
            if not reports:
                out("no templates found")
                return 1
            for r in reports:
                out(f"{'ok  ' if r.passed else 'FAIL'} {r.template or r.dir} ({len(r.fixtures)} fixtures)")
                for f in r.failures:
                    out(f"     {f}")
                if r.certification:
                    c = r.certification
                    out(f"     certifiable for {c['document']}: {'yes' if c['certifiable'] else 'no (' + (', '.join(c['missing']) or c.get('note', '')) + ')'}")
            return 0 if all(r.passed for r in reports) else 1
        with open(a.file, encoding="utf-8") as fh:
            m = json.load(fh)
        problems = validate(m)
        for f, c in problems:
            out(f"{f}: {c}")
        if problems:
            return 1
        out(f"valid: Tubebe lists it in the connector catalogue as {m['connector']}/{m['version']}.json when the connector is released")
        return 0
    except (ValueError, OSError) as e:
        out(f"tubebe-connect: {e}")
        return 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
