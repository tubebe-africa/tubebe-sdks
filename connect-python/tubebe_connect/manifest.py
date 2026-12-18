# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The capability manifest, ``tubebe.connector/1``: what a connector version declares it does, checked by the same
rules as the API's connector catalogue (GET /v1/connectors). An adapter's ``capabilities()`` returns it."""

from __future__ import annotations

import re
from datetime import date
from typing import Any

FORMAT = "tubebe.connector/1"
SYSTEM_TYPES = ("erp", "wms", "pos", "ecommerce", "tms", "other")
HOSTINGS = ("customer_installed", "tubebe_hosted", "edge_agent", "partner_hosted", "integration_platform")
ASSURANCES = ("tested_by_tubebe", "certified")
ENVIRONMENTS = ("sandbox", "production")
DOCUMENT_TYPES = ("order", "order_response", "despatch_advice", "receipt_advice", "invoice", "credit_note", "product", "offer", "stock", "shipment",
                  "delivery", "other")
ROLES = ("supplier", "buyer", "carrier")
FEATURES = ("partial_acceptance", "partial_shipment", "backorders", "credit_notes", "lot_and_expiry", "serials", "kra_pin", "etims_references",
            "stock_snapshots", "stock_of_record_external", "price_lists", "units_of_measure")
FEATURE_VALUES = ("supported", "unsupported", "not_applicable")
KEYS = ("format", "connector", "version", "display_name", "vendor", "system_type", "description", "hosting", "publisher", "assurance",
        "environments", "released_at", "deprecated_at", "expires_at", "successor", "documents", "features", "refused", "limits", "docs_url",
        "scopes", "readiness", "supported_versions", "support", "licence", "changes")
# How far a version has been proven (optional; every connector Tubebe publishes has it). A manifest declares only these
# states, each with its evidence; certification_pending and certified come from Tubebe's certificate register, and
# Tubebe writes the label.
DECLARABLE_READINESS = ("contract_tested", "integration_tested", "vendor_sandbox_run", "live_validated", "retired")
DERIVED_READINESS = ("certification_pending", "certified")
EVIDENCE_KINDS = ("contract_tests", "ci_integration_run", "vendor_sandbox_run", "customer_system_run")
EVIDENCE_SCOPES = ("read_write", "read_only")
IMPLEMENTATIONS = ("self_service", "partner_assisted")
_STATE_EVIDENCE = {"contract_tested": "contract_tests", "integration_tested": "ci_integration_run", "vendor_sandbox_run": "vendor_sandbox_run",
                   "live_validated": "customer_system_run"}

_NAME = re.compile(r"[a-z][a-z0-9-]{1,39}")
_SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?")
_TEMPLATE = re.compile(r"[a-z0-9][a-z0-9.-]*/[A-Za-z0-9._-]+/(in|out)@(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?")
_EVENT = re.compile(r"[a-z][a-z_]*(\.[a-z][a-z_]*)+")
_LIMIT_KEY = re.compile(r"[a-z][a-z0-9_]{0,63}")
_SCOPE = re.compile(r"[a-z][a-z_]*:(read|write)")


def _date(s: Any) -> date | None:
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def validate(m: Any) -> list[tuple[str, str]]:
    """(field, code) for every rule the manifest breaks; empty when valid."""
    out: list[tuple[str, str]] = []
    add = lambda f, c: out.append((f, c))  # noqa: E731
    if not isinstance(m, dict):
        return [("", "must_be_an_object")]
    for k in m:
        if k not in KEYS:
            add(k, "unknown_field")

    def text(f: str, n: int) -> None:
        v = m.get(f)
        if not isinstance(v, str) or not v.strip() or len(v) > n:
            add(f, f"must_be_1_to_{n}_characters")

    def one_of(f: str, v: Any, allowed: tuple[str, ...]) -> None:
        if v not in allowed:
            add(f, "unknown_value")

    if m.get("format") != FORMAT:
        add("format", f"must_be_{FORMAT}")
    if not isinstance(m.get("connector"), str) or not _NAME.fullmatch(m["connector"]):
        add("connector", "must_be_a_lowercase_name")
    if not isinstance(m.get("version"), str) or not _SEMVER.fullmatch(m["version"]):
        add("version", "must_be_semver")
    for f, n in (("display_name", 100), ("vendor", 100), ("description", 1000), ("publisher", 100)):
        text(f, n)
    one_of("system_type", m.get("system_type"), SYSTEM_TYPES)
    one_of("hosting", m.get("hosting"), HOSTINGS)
    one_of("assurance", m.get("assurance"), ASSURANCES)
    envs = m.get("environments")
    if not isinstance(envs, list) or not envs:
        add("environments", "required")
    else:
        for i, e in enumerate(envs):
            one_of(f"environments[{i}]", e, ENVIRONMENTS)
    released, dep, exp = _date(m.get("released_at")), m.get("deprecated_at"), m.get("expires_at")
    if not released:
        add("released_at", "must_be_a_date")
    if dep is not None and (not _date(dep) or (released and _date(dep) < released)):  # type: ignore[operator]
        add("deprecated_at", "must_be_a_date_after_released_at")
    if exp is not None:
        if dep is None:
            add("expires_at", "needs_deprecated_at")
        elif not _date(exp):
            add("expires_at", "must_be_a_date")
        elif _date(dep):
            d = _date(dep)
            assert d is not None
            floor = date(d.year + 1, 3, 1) if (d.month, d.day) == (2, 29) else d.replace(year=d.year + 1)
            if _date(exp) < floor:  # type: ignore[operator]
                add("expires_at", "at_least_12_months_after_deprecated_at")
    succ = m.get("successor")
    if succ is not None and (not isinstance(succ, str) or not _SEMVER.fullmatch(succ) or succ == m.get("version")):
        add("successor", "must_be_another_version")
    url = m.get("docs_url")
    if url is not None and (not isinstance(url, str) or not url.startswith("https://")):
        add("docs_url", "must_be_https")
    docs = m.get("documents")
    if not isinstance(docs, list) or not docs:
        add("documents", "required")
    else:
        seen: set[str] = set()
        for i, d in enumerate(docs):
            f = f"documents[{i}]."
            if not isinstance(d, dict):
                add(f"documents[{i}]", "must_be_an_object")
                continue
            for k in d:
                if k not in ("document", "direction", "template", "triggers", "roles", "description"):
                    add(f + k, "unknown_field")
            one_of(f + "document", d.get("document"), DOCUMENT_TYPES)
            one_of(f + "direction", d.get("direction"), ("inbound", "outbound"))
            t = d.get("template")
            if not isinstance(t, str) or not _TEMPLATE.fullmatch(t):
                add(f + "template", "must_be_a_template_reference")
            else:
                if (t.split("@")[0].split("/")[2] == "in") != (d.get("direction") == "inbound"):
                    add(f + "template", "must_match_direction")
                if t in seen:
                    add(f + "template", "duplicate")
                seen.add(t)
            triggers = d.get("triggers") if isinstance(d.get("triggers"), list) else []
            for j, e in enumerate(triggers):
                if not isinstance(e, str) or not _EVENT.fullmatch(e):
                    add(f"{f}triggers[{j}]", "must_be_an_event_type")
            if d.get("direction") == "outbound" and not triggers:
                add(f + "triggers", "required_for_outbound")
            roles = d.get("roles") if isinstance(d.get("roles"), list) else []
            if not roles:
                add(f + "roles", "required")
            for j, r in enumerate(roles):
                one_of(f"{f}roles[{j}]", r, ROLES)
    for k, v in (m.get("features") or {}).items():
        one_of(f"features.{k}", k, FEATURES)
        one_of(f"features.{k}", v, FEATURE_VALUES)
    for i, r in enumerate(m.get("refused") or []):
        r = r if isinstance(r, dict) else {}
        if not isinstance(r.get("what"), str) or not r["what"].strip() or len(r["what"]) > 300:
            add(f"refused[{i}].what", "must_be_1_to_300_characters")
        if not isinstance(r.get("reason"), str) or not r["reason"].strip() or len(r["reason"]) > 1000:
            add(f"refused[{i}].reason", "must_be_1_to_1000_characters")
    for k, v in (m.get("limits") or {}).items():
        if not _LIMIT_KEY.fullmatch(k):
            add(f"limits.{k}", "must_be_a_snake_case_key")
        if not (isinstance(v, (int, float)) and not isinstance(v, bool) or isinstance(v, str) and 0 < len(v) <= 200):
            add(f"limits.{k}", "must_be_a_number_or_a_string")
    r = m.get("readiness")
    if r is not None:
        r = r if isinstance(r, dict) else {}
        for k in r:
            if k not in ("state", "system", "evidence"):
                add(f"readiness.{k}", "computed_by_tubebe" if k == "label" else "unknown_field")
        state = r.get("state")
        if state in DERIVED_READINESS:
            add("readiness.state", "derived_not_declared")
        else:
            one_of("readiness.state", state, DECLARABLE_READINESS)
        if not isinstance(r.get("system"), str) or not r["system"].strip() or len(r["system"]) > 100:
            add("readiness.system", "must_be_1_to_100_characters")
        ev = r.get("evidence") if isinstance(r.get("evidence"), list) else []
        for i, e in enumerate(ev):
            e = e if isinstance(e, dict) else {}
            f = f"readiness.evidence[{i}]."
            one_of(f + "kind", e.get("kind"), EVIDENCE_KINDS)
            one_of(f + "scope", e.get("scope"), EVIDENCE_SCOPES)
            for k, n in (("environment", 200), ("result", 200), ("ref", 300)):
                v = e.get(k)
                if not isinstance(v, str) or not v.strip() or len(v) > n:
                    add(f + k, f"must_be_1_to_{n}_characters")
            if not _date(e.get("date")):
                add(f + "date", "must_be_a_date")
        need = _STATE_EVIDENCE.get(state) if isinstance(state, str) else None
        if need and not any(isinstance(e, dict) and e.get("kind") == need for e in ev):
            add("readiness.evidence", f"needs_{need}")
        if state == "retired" and dep is None:
            add("readiness.state", "retired_needs_deprecated_at")
        if m.get("assurance") != "tested_by_tubebe":
            add("assurance", "must_be_tested_by_tubebe")
    sc = m.get("scopes")
    if sc is not None:
        if not isinstance(sc, list):
            add("scopes", "must_be_a_list")
        else:
            for i, s in enumerate(sc):
                if not isinstance(s, str) or not _SCOPE.fullmatch(s):
                    add(f"scopes[{i}]", "must_be_a_scope")
                elif i > 0 and isinstance(sc[i - 1], str) and s <= sc[i - 1]:
                    add(f"scopes[{i}]", "must_be_sorted_and_unique")
    sv = m.get("supported_versions")
    if sv is not None and (not isinstance(sv, list) or any(not isinstance(v, str) or not v.strip() or len(v) > 100 for v in sv)):
        add("supported_versions", "must_be_a_list_of_names")
    sp = m.get("support")
    if sp is not None:
        sp = sp if isinstance(sp, dict) else {}
        for k, n in (("maintainer", 100), ("boundary", 1000)):
            if not isinstance(sp.get(k), str) or not sp[k].strip() or len(sp[k]) > n:
                add(f"support.{k}", f"must_be_1_to_{n}_characters")
        one_of("support.implementation", sp.get("implementation"), IMPLEMENTATIONS)
    for k, n in (("licence", 200), ("changes", 2000)):
        if m.get(k) is not None and (not isinstance(m[k], str) or len(m[k]) > n):
            add("licence", "too_long")
    return out
