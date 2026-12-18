# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The fixture runner: templates are tested by their fixtures, and the same fixture files pass in the Go, TypeScript
and Python engines. Layout, one directory per version:

    <root>/<system>/<object>/<direction>/<version>/template.json
    <root>/<system>/<object>/<direction>/<version>/fixtures/<case>.json
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any

from .mapping import Engine, RefusedError, Template, dumps, join_key, parse_json

TEMPLATE_FILE = "template.json"


@dataclass
class FixtureResult:
    name: str
    passed: bool = False
    failures: list[str] = field(default_factory=list)


@dataclass
class TemplateReport:
    dir: str
    template: str | None = None
    failures: list[str] = field(default_factory=list)
    fixtures: list[FixtureResult] = field(default_factory=list)
    coverage: dict[str, Any] | None = None
    data_classes: dict[str, Any] | None = None
    certification: dict[str, Any] | None = None

    @property
    def passed(self) -> bool:
        return not self.failures


def run_dir(root: str, engine: Engine | None = None) -> list[TemplateReport]:
    """Loads every template under root and runs its fixtures; one report per template directory, sorted."""
    engine = engine or Engine()
    dirs = []
    for d, _, files in os.walk(root):
        if TEMPLATE_FILE in files:
            dirs.append(os.path.relpath(d, root).replace(os.sep, "/"))
    return [_run_template(root, d, engine) for d in sorted(dirs)]


def _run_template(root: str, d: str, engine: Engine) -> TemplateReport:
    rep = TemplateReport(dir=d)
    try:
        with open(os.path.join(root, d, TEMPLATE_FILE), encoding="utf-8") as fh:
            t = engine.load(fh.read())
    except Exception as e:  # noqa: BLE001 - every load problem is a failure of the template
        rep.failures.append(f"{TEMPLATE_FILE}: {e}")
        return rep
    rep.template = t.ref
    want = f"{t.system}/{t.object}/{t.direction}/{t.version}"
    if d != want:
        rep.failures.append(f"template {t.ref} is in {d}; it belongs in {want}")
    rep.coverage, rep.data_classes, rep.certification = t.coverage(), t.data_classes(), t.certify()
    fx_dir = os.path.join(root, d, "fixtures")
    names = sorted(os.listdir(fx_dir)) if os.path.isdir(fx_dir) else []
    for name in names:
        if not name.endswith(".json"):
            continue
        res = _run_fixture(os.path.join(fx_dir, name), t, engine)
        res.name = f"fixtures/{name}"
        rep.fixtures.append(res)
        rep.failures.extend(f"{res.name}: {f}" for f in res.failures)
    if not rep.fixtures:
        rep.failures.append("no fixtures: every template has at least one fixtures/<case>.json")
    return rep


def _run_fixture(path: str, t: Template, engine: Engine) -> FixtureResult:
    res = FixtureResult(name="")
    try:
        with open(path, encoding="utf-8") as fh:
            fx = parse_json(fh.read())
        if not isinstance(fx, dict):
            raise ValueError("want an object")
        for obj, keys in ((fx, {"description", "options", "input", "expect"}), (fx.get("options") or {}, {"allow_partial", "personal_data_enabled", "profile"}),
                          (fx.get("expect") or {}, {"output", "dropped_fields", "refused"})):
            for k in obj:
                if k not in keys:
                    raise ValueError(f'json: unknown field "{k}"')
    except Exception as e:  # noqa: BLE001
        res.failures.append(f"not a fixture: {e}")
        return res
    expect = fx.get("expect") or {}
    output = expect.get("output")
    has_output = output is not None
    refused = expect.get("refused") or []
    dropped = expect.get("dropped_fields") or []
    if has_output == bool(refused):
        res.failures.append("expect names either an output or the refusals")
        return res
    if refused and dropped:
        res.failures.append("a refused message drops nothing: expect.dropped_fields belongs with an output")
        return res
    o = fx.get("options") or {}
    profile = None
    if isinstance(o.get("profile"), dict):
        import json

        profile = json.loads(dumps(o["profile"]))
    try:
        got = engine.run(t, fx.get("input"), allow_partial=o.get("allow_partial") is True, personal_data_enabled=o.get("personal_data_enabled") is True,
                         profile=profile)
        if not has_output:
            res.failures.append("mapped, but refusals were expected: " + ", ".join(f"{r.get('field')} {r.get('code')}" for r in refused))
        else:
            res.failures.extend(f"output {d}" for d in diff_json("", output, got.output))
            if sorted(dropped) != got.dropped_fields:
                res.failures.append(f"dropped_fields: want {sorted(dropped)}, got {got.dropped_fields}")
    except RefusedError as e:
        if has_output:
            res.failures.append(f"refused, but an output was expected: {e}")
        else:
            used = [False] * len(e.refusals)
            for w in refused:
                i = next((j for j, g in enumerate(e.refusals) if not used[j] and g.code == w.get("code") and g.field == w.get("field")
                          and (w.get("critical") is None or w.get("critical") == g.critical)), None)
                if i is None:
                    res.failures.append(f"expected refusal {w.get('field')} {w.get('code')} was not raised")
                else:
                    used[i] = True
            for j, g in enumerate(e.refusals):
                if not used[j]:
                    res.failures.append(f"unexpected refusal {g.field} {g.code} ({g.detail})")
    except Exception as e:  # noqa: BLE001
        res.failures.append(str(e))
    res.passed = not res.failures
    return res


def diff_json(at: str, want: Any, got: Any) -> list[str]:
    """Where two decoded JSON trees differ; numbers compare as written ("2" is not "2.00")."""
    label = at or "(root)"
    if isinstance(want, dict):
        if not isinstance(got, dict):
            return [f"at {label}: want an object, got {dumps(got)}"]
        out: list[str] = []
        for k in sorted(set(want) | set(got)):
            p = join_key(at, k)
            if k not in got:
                out.append(f"at {p}: missing, want {dumps(want[k])}")
            elif k not in want:
                out.append(f"at {p}: unexpected {dumps(got[k])}")
            else:
                out.extend(diff_json(p, want[k], got[k]))
        return out
    if isinstance(want, list):
        if not isinstance(got, list):
            return [f"at {label}: want an array, got {dumps(got)}"]
        if len(want) != len(got):
            return [f"at {label}: want {len(want)} elements, got {len(got)}"]
        return [d for i, (w, g) in enumerate(zip(want, got)) for d in diff_json(f"{at}[{i}]", w, g)]
    return [] if dumps(want) == dumps(got) else [f"at {label}: want {dumps(want)}, got {dumps(got)}"]
