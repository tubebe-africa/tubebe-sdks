# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""A connector's templates at run time: each loads only after its fixtures pass, is found by its exact version, and
a refusal becomes an IntegrationProblem naming the template, the field and the document."""

from __future__ import annotations

import os
import re
from typing import Any

from .connect import IntegrationProblem, ProblemDetail
from .fixtures import TEMPLATE_FILE, run_dir
from .mapping import Engine, RefusedError, Result, Template


def _exception_code(code: str, f: str) -> str:
    if code in ("unsupported_field", "undeclared_field"):
        return "unsupported_field"
    if code == "unmapped_code" and re.search(r"(^|[._:])(unit|uom|unit_code)([.\[]|$)", f, re.I):
        return "unmapped_unit"
    return "other"


class MappingRuntime:
    def __init__(self, engine: Engine | None = None) -> None:
        self.engine = engine or Engine()
        self._by_ref: dict[str, Template] = {}

    @classmethod
    def from_dir(cls, root: str, engine: Engine | None = None) -> "MappingRuntime":
        rt = cls(engine)
        reports = run_dir(root, rt.engine)
        bad = [r for r in reports if not r.passed]
        if bad:
            raise ValueError("templates failed their fixtures:\n" + "\n".join(f"{r.dir}: {'; '.join(r.failures)}" for r in bad))
        for r in reports:
            with open(os.path.join(root, r.dir, TEMPLATE_FILE), encoding="utf-8") as fh:
                rt.add(rt.engine.load(fh.read()))
        return rt

    def add(self, t: Template) -> None:
        if t.ref in self._by_ref:
            raise ValueError(f"template {t.ref} is loaded twice")
        self._by_ref[t.ref] = t

    def get(self, ref: str) -> Template:
        if ref.endswith("@latest"):
            raise ValueError(f"{ref}: @latest is resolved only when a connection is created or upgraded; a running connection names an exact version")
        if ref not in self._by_ref:
            raise ValueError(f"no template {ref} is loaded")
        return self._by_ref[ref]

    def refs(self) -> list[str]:
        return sorted(self._by_ref)

    def map(self, ref: str, doc: str | dict[str, Any], **options: Any) -> Result:
        try:
            return self.engine.run(self.get(ref), doc, **options)
        except RefusedError as e:
            raise IntegrationProblem([ProblemDetail(code=_exception_code(r.code, r.field), stage="map", source="connection", field=r.field,
                                                    source_code=r.code, detail=f"{r.template}{f' (document {r.document})' if r.document else ''}: {r.field} {r.code}: {r.detail}"[:1000])
                                      for r in e.refusals]) from None
