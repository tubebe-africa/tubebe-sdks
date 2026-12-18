# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The connector side of @tubebe/connect, for Python: errors, idempotency keys, the durable store, the gateway on the
public API, the adapter contract and the sync runner. Names and behaviour follow the TypeScript package (sdk/connect),
so a connector's design carries over between the two.

Rules every connector keeps: refuse by default (a populated field no template declares is refused, never dropped);
nothing silent (every problem becomes an integration exception); idempotent and resumable (events applied once by
ID from the commit-safe /events cursor, source records pulled by change time, every write carrying a derived key and
recorded durably); never matched by name; stock written only for outlets whose stock of record is this connection;
no secrets in files. The runner stops where the connector kit is off, and when the connection is disabled or
contained.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Literal, Protocol

ExceptionSource = Literal["tubebe", "connection", "source_system"]
CON_ID = re.compile(r"con_[0-9A-HJKMNP-TV-Z]{26}")


# --------------------------------------------------------------------------------------------- errors


@dataclass
class ProblemDetail:
    code: str
    stage: str
    source: ExceptionSource
    detail: str
    source_code: str | None = None
    field: str | None = None


class IntegrationProblem(Exception):
    """A permanent problem: reported as an integration exception."""

    def __init__(self, problems: ProblemDetail | list[ProblemDetail]) -> None:
        self.problems = problems if isinstance(problems, list) else [problems]
        super().__init__("; ".join(f"{p.code}{f' ({p.field})' if p.field else ''}: {p.detail}" for p in self.problems))

    @property
    def primary(self) -> ProblemDetail:
        return self.problems[0]


class TransientProblem(Exception):
    """Network, 429, 5xx, a lock: retried, then dead-lettered as connector_unavailable."""

    def __init__(self, message: str, *, source: ExceptionSource, source_code: str | None = None, retry_after: float | None = None,
                 held: bool = False) -> None:
        super().__init__(message)
        self.source, self.source_code, self.retry_after = source, source_code, retry_after
        # Held by the organisation's spending cap (409 spending_cap_reached, pause mode): nothing was written; the item
        # is kept, the attempt is not counted and it is never dead-lettered.
        self.held = held


class ConnectorStopped(Exception):
    """The connector must stop: kit off, connection disabled or contained, credentials refused, misconfigured."""

    def __init__(self, reason: str, message: str) -> None:
        super().__init__(message)
        self.reason = reason


def problem(code: str, detail: str, *, stage: str = "map", source: ExceptionSource = "connection", field: str | None = None,
            source_code: str | None = None) -> IntegrationProblem:
    return IntegrationProblem(ProblemDetail(code=code, stage=stage, source=source, detail=detail, field=field, source_code=source_code))


# --------------------------------------------------------------------------------------------- keys


def sha256_hex(data: str | bytes) -> str:
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def _part(v: object) -> str:
    return re.sub(r"[^A-Za-z0-9._:-]", "_", str(v).strip())


def idempotency_key(system: str, store: str, record: str, version: object, max_len: int = 255) -> str:
    """``<system>:<store>:<record>:<version>``; hashed (keeping a readable prefix) when too long or too short."""
    key = ":".join(_part(x) for x in (system, store, record, version))
    if 8 <= len(key) <= max_len:
        return key
    return f"{_part(system)}:h:{sha256_hex(chr(0).join([system, store, record, str(version)]))}"[:max_len]


def operation_id(system: str, store: str, record: str, version: object) -> str:
    return idempotency_key(system, store, record, version, 128)


# --------------------------------------------------------------------------------------------- store


def empty_state() -> dict[str, Any]:
    return {"pull_cursors": {}, "applied_events": {}, "writes": {}, "messages": {}, "reported_exceptions": {}, "xref": {}}


class Store(Protocol):
    def load(self) -> dict[str, Any]: ...
    def save(self, state: dict[str, Any]) -> None: ...


class MemoryStore:
    def __init__(self) -> None:
        self.state = empty_state()

    def load(self) -> dict[str, Any]:
        return json.loads(json.dumps(self.state))

    def save(self, state: dict[str, Any]) -> None:
        self.state = json.loads(json.dumps(state))


class FileStore:
    """One JSON file per connection, written atomically (a temporary file, then a rename)."""

    def __init__(self, path: str) -> None:
        self.path = path

    def load(self) -> dict[str, Any]:
        try:
            with open(self.path, encoding="utf-8") as fh:
                return {**empty_state(), **json.load(fh)}
        except FileNotFoundError:
            return empty_state()

    def save(self, state: dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(self.path)), suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=1)
            fh.write("\n")
        os.replace(tmp, self.path)


# --------------------------------------------------------------------------------------------- gateway


class Gateway:
    """The public API with the connector rules: Tubebe-Connection and a derived Idempotency-Key on every write, the
    kit gate, and problem classification. ``client`` is an authenticated client of the ``tubebe`` SDK
    (``tubebe.connect(...)``); every call goes through its transport (tokens and retries)."""

    def __init__(self, client: Any, connection_id: str, log: Callable[[str], None] | None = None) -> None:
        if not CON_ID.fullmatch(connection_id):
            raise ConnectorStopped("not_configured", f"connection_id must be a con_ ID (GET /connections), not {connection_id!r}")
        self.client = client
        self.connection_id = connection_id
        # Every answer of 400 or more is logged with its X-Request-Id (control CC-07; answer_line), by default to the
        # "tubebe_connect" logger. Found missing by the ERPNext certification run 7, 2026-12-09.
        self._log: Callable[[str], None] = log or logging.getLogger("tubebe_connect").warning
        # After a 429 nothing at all is sent until its Retry-After has passed (control CC-21; the same rule as the
        # TypeScript kit's pace.ts). Found by the ERPNext certification run 5, 2026-12-08.
        self._not_before = 0.0
        self._clock: Callable[[], float] = time.monotonic
        self._sleep: Callable[[float], None] = time.sleep

    def _pace(self) -> None:
        wait = self._not_before - self._clock()
        if wait > 0:
            self._sleep(wait)

    def _slow_down(self, retry_after: Any) -> None:
        seconds = retry_after_seconds(retry_after)
        self._not_before = max(self._not_before, self._clock() + min(RETRY_AFTER_CAP_SECONDS, 1.0 if seconds is None else seconds))

    def write_headers(self, idempotency_key_: str) -> dict[str, str]:
        return {"Tubebe-Connection": self.connection_id, "Idempotency-Key": idempotency_key_}

    def request(self, method: str, path: str, *, what: str | None = None, json_body: Any = None, params: dict[str, Any] | None = None,
                headers: dict[str, str] | None = None, not_found: str = "other") -> Any:
        what = what or f"{method} {path}"
        try:
            from tubebe import ApiError, NetworkError  # the SDK this package builds on
        except ImportError:  # pragma: no cover
            ApiError = NetworkError = ()  # type: ignore[assignment,misc]
        try:
            # every call names the connection, reads included: Tubebe meters a connector's own traffic apart from the
            # business's application calls, the same for every publisher's connector
            self._pace()
            resp = self.client.get_httpx_client().request(method, "/v1" + path, json=json_body, params=params,
                                                          headers={"Tubebe-Connection": self.connection_id, **(headers or {})})
        except NetworkError as e:  # type: ignore[misc]
            raise TransientProblem(f"{what}: {e}", source="tubebe") from e
        except ApiError as e:  # type: ignore[misc]
            self._log(answer_line(method, "/v1" + path, getattr(e, "status", 0), getattr(e, "code", ""), getattr(e, "request_id", None)))
            if getattr(e, "status", 0) == 429:
                self._slow_down(getattr(e, "retry_after", None))
            classify(e, what, not_found)
        if resp.status_code == 429:
            self._slow_down(resp.headers.get("Retry-After"))
        if resp.status_code >= 400:
            from tubebe import ApiError as _ApiError

            err = _ApiError.from_response(resp)
            self._log(answer_line(method, "/v1" + path, resp.status_code, getattr(err, "code", ""), resp.headers.get("X-Request-Id")))
            classify(err, what, not_found)
        return resp.json() if resp.content else None

    def gate(self) -> dict[str, Any]:
        try:
            c = self.request("GET", f"/connections/{self.connection_id}")
        except IntegrationProblem as e:
            if e.primary.source_code in ("not_found", "http_404"):
                raise ConnectorStopped("kit_disabled", f"GET /connections/{self.connection_id} answered 404: the connector kit is off for this organisation, or the connection is not yours") from e
            raise
        if c.get("status") == "disabled":
            raise ConnectorStopped("connection_disabled", f"connection {self.connection_id} is disabled: the connector stops")
        if c.get("contained_at"):
            raise ConnectorStopped("connection_contained", f"connection {self.connection_id} is contained by Tubebe security: the connector stops")
        return c

    def report_sync(self, status: str, at: datetime | None = None, latency_ms: float | None = None) -> None:
        body: dict[str, Any] = {"last_sync_at": (at or datetime.now(timezone.utc)).isoformat().replace("+00:00", "Z"), "last_sync_status": status}
        if latency_ms is not None:
            body["last_sync_latency_ms"] = max(0, min(86_400_000, round(latency_ms)))
        self.request("PATCH", f"/connections/{self.connection_id}", json_body=body, headers={"Tubebe-Connection": self.connection_id})

    def events_page(self, cursor: str | None, limit: int = 100) -> dict[str, Any]:
        params: dict[str, Any] = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return self.request("GET", "/events", params=params)

    def get_event(self, event_id: str) -> dict[str, Any]:
        return self.request("GET", f"/events/{event_id}")

    def report_exception(self, body: dict[str, Any], key: str) -> dict[str, Any]:
        return self.request("POST", "/integration-exceptions", json_body=body, headers={"Idempotency-Key": key})

    def record_message(self, body: dict[str, Any], key: str) -> dict[str, Any]:
        return self.request("POST", "/integration-messages", json_body=body, headers={"Idempotency-Key": key})

    def record_attempt(self, message_id: str, body: dict[str, Any], key: str) -> dict[str, Any]:
        return self.request("POST", f"/integration-messages/{message_id}/attempts", json_body=body, headers={"Idempotency-Key": key})

    def messages_in_state(self, state: str, limit: int = 100) -> list[dict[str, Any]]:
        return self.request("GET", "/integration-messages", params={"connection_id": self.connection_id, "state": state, "limit": limit})["data"]


RETRY_AFTER_CAP_SECONDS = 300.0


def retry_after_seconds(value: Any) -> float | None:
    """Seconds to wait from a Retry-After value: a number, delay-seconds or an HTTP date; None when absent or unreadable."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return max(0.0, float(value))
    s = str(value).strip()
    if not s:
        return None
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return float(s)
    from email.utils import parsedate_to_datetime

    try:
        at = parsedate_to_datetime(s)
    except (TypeError, ValueError):
        return None
    if at.tzinfo is None:
        at = at.replace(tzinfo=timezone.utc)
    return max(0.0, (at - datetime.now(timezone.utc)).total_seconds())


_SAFE_ID = re.compile(r"[A-Za-z0-9._:-]{1,128}")
_SAFE_CODE = re.compile(r"[a-z0-9_]{1,64}")


def _safe_id(request_id: Any) -> str:
    if not request_id:
        return "none"
    return request_id if isinstance(request_id, str) and _SAFE_ID.fullmatch(request_id) else "unreadable"


def request_ref(request_id: Any) -> str:
    """" (X-Request-Id <id>)", or "" when the answer carried none (control CC-07)."""
    return f" (X-Request-Id {_safe_id(request_id)})" if request_id else ""


def answer_line(method: str, path: str, status: int, code: Any, request_id: Any) -> str:
    """One log line for a problem answer: status, the problem's code, method, path (no query) and X-Request-Id. The
    same line as the TypeScript kit's requestid.ts; a connector branches on code, never on title or detail."""
    shown = code if isinstance(code, str) and _SAFE_CODE.fullmatch(code) else f"http_{status}"
    return f"Tubebe answered {status} {shown} to {method} {path.split('?', 1)[0]} (X-Request-Id {_safe_id(request_id)})"


def classify(err: Any, what: str, not_found: str = "other") -> None:
    """What a failed call becomes: transient (retried), stopped (401, contained), or an integration exception."""
    status, code = getattr(err, "status", 0), getattr(err, "code", "")
    ref = request_ref(getattr(err, "request_id", None))  # CC-07: every message names the request it answered
    if status == 429 and code != "probation_rate_limited" or (status >= 500 and code != "not_configured") or code == "probation_rate_limited":
        raise TransientProblem(f"{what}{ref}: {err}", source="tubebe", source_code=code)
    if code == "spending_cap_reached":
        raise TransientProblem(f"{what}{ref}: {err}", source="tubebe", source_code=code, held=True)
    if status == 401:
        raise ConnectorStopped("auth_failed", f"{what}{ref}: Tubebe refused the connector's credentials (401 {code})")
    if code == "connection_contained":
        raise ConnectorStopped("connection_contained", f"{what}{ref}: the connection is contained by Tubebe security")
    ex = "other"
    if code in ("duplicate_number", "duplicate_sku"):
        ex = "duplicate_document"
    elif code == "price_change_not_supported":
        ex = "price_change_not_supported"
    elif status == 409:
        ex = "state_conflict"
    elif status == 404:
        ex = not_found
    fields = "; ".join(f"{e.field} {e.code}" for e in (getattr(err, "errors", None) or []))
    detail = f"{what}{ref}: Tubebe answered {status} {code}" + (f": {err.detail}" if getattr(err, "detail", None) else "") + (f". Fields: {fields}" if fields else "")
    raise IntegrationProblem(ProblemDetail(code=ex, stage="apply", source="tubebe", source_code=code, detail=detail[:1000]))


def stock_authority(location: dict[str, Any], connection_id: str) -> tuple[bool, str]:
    """Whether this connection may write the outlet's stock (Location.stock_of_record), and why not."""
    sor = location.get("stock_of_record")
    if sor is None:
        return False, "the outlet does not show its stock of record: Tubebe is its stock of record"
    if sor != "external":
        return False, "Tubebe's ledger is the outlet's stock of record"
    if location.get("stock_of_record_status") == "switching":
        return False, "the outlet's stock of record is being switched"
    cfg = location.get("stock_of_record_config") or {}
    if cfg.get("connection_id") != connection_id:
        return False, f"the outlet's stock of record is another connection ({cfg.get('connection_id') or 'none'})"
    return True, ""


# --------------------------------------------------------------------------------------------- adapter and runner


class Adapter(Protocol):
    """The published adapter contract (the same methods as @tubebe/connect's Adapter, in snake_case)."""

    system: str
    store: str

    def connect(self) -> dict[str, str]: ...
    def capabilities(self) -> dict[str, Any]: ...
    def health(self) -> dict[str, Any]: ...
    def handles(self, event_type: str) -> bool: ...
    def apply_event(self, event: dict[str, Any], run: "RunContext") -> dict[str, Any]: ...
    def describe_event(self, event: dict[str, Any]) -> dict[str, Any]: ...
    def pull_kinds(self) -> list[str]: ...
    def pull(self, kind: str, since: dict[str, Any] | None, limit: int) -> list[dict[str, Any]]: ...
    def apply_record(self, record: dict[str, Any], run: "RunContext") -> dict[str, Any]: ...
    def document_type_of(self, kind: str) -> str: ...


@dataclass
class RunContext:
    gateway: Gateway
    connection_id: str
    state: dict[str, Any]
    allow_partial: bool
    log: Callable[[str], None]

    def find_write(self, key: str) -> dict[str, Any] | None:
        return self.state["writes"].get(key)

    def record_write(self, key: str, ref: str) -> None:
        self.state["writes"][key] = {"key": key, "ref": ref, "at": _now()}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


@dataclass
class RunReport:
    outbound: dict[str, int] = field(default_factory=lambda: {"applied": 0, "skipped": 0, "failed": 0, "retrying": 0})
    inbound: dict[str, int] = field(default_factory=lambda: {"applied": 0, "skipped": 0, "failed": 0, "retrying": 0})
    exceptions: int = 0
    stopped: str | None = None


class Runner:
    """One sync pass over both directions (the TypeScript Runner's behaviour): the gate, the /events log from its
    cursor, each pull kind from its cursor, permanent problems reported once, transient ones retried then
    dead-lettered, and the sync reported with the pass's duration. With ``record_messages``, every message and
    attempt is recorded on Tubebe, which then dead-letters on the final attempt itself."""

    def __init__(self, adapter: Adapter, gateway: Gateway, store: Store, *, record_messages: bool = False, backend: str | None = None) -> None:
        self.adapter, self.gateway, self.store = adapter, gateway, store
        self.record_messages = record_messages
        self.backend = backend or adapter.system

    def run(self, *, max_attempts: int = 5, page_size: int = 100, allow_partial: bool = False, log: Callable[[str], None] | None = None) -> RunReport:
        log = log or (lambda _m: None)
        started = time.monotonic()
        report = RunReport()
        try:
            self.gateway.gate()
        except ConnectorStopped as e:
            report.stopped = str(e)
            return report
        state = self.store.load()
        run = RunContext(self.gateway, self.gateway.connection_id, state, allow_partial, log)
        try:
            self._outbound(state, run, report, max_attempts, page_size)
            self._inbound(state, run, report, max_attempts, page_size)
        except ConnectorStopped as e:
            self.store.save(state)
            report.stopped = str(e)
            return report
        self.store.save(state)
        bad = report.outbound["failed"] + report.inbound["failed"] + report.outbound["retrying"] + report.inbound["retrying"]
        good = report.outbound["applied"] + report.inbound["applied"]
        try:
            self.gateway.report_sync("succeeded" if bad == 0 else "partial" if good else "failed", latency_ms=(time.monotonic() - started) * 1000)
        except Exception as e:  # noqa: BLE001
            log(f"could not record the sync on the connection: {e}")
        return report

    def _outbound(self, state: dict[str, Any], run: RunContext, report: RunReport, max_attempts: int, page_size: int) -> None:
        if self.record_messages:
            for m in self.gateway.messages_in_state("replay_requested"):
                msg = state["messages"].get(m["external_id"])
                if msg and m.get("direction") == "outbound":
                    state["applied_events"].pop(m["external_id"], None)
                    msg.update(attempts=0, state="replay")
        for msg in list(state["messages"].values()):
            if msg["direction"] == "outbound" and msg["state"] == "replay":
                ev = self.gateway.get_event(msg["id"])
                out = self._process(state, run, report, max_attempts, ev["id"], "outbound", ev,
                                    lambda e=ev: self.adapter.describe_event(e), lambda e=ev: self.adapter.apply_event(e, run))
                if out == "retry":
                    report.outbound["retrying"] += 1
                    return
                report.outbound[out] += 1
                state["applied_events"][ev["id"]] = out
                self.store.save(state)
        while True:
            page = self.gateway.events_page(state.get("events_cursor"), page_size)
            for ev in page["data"]:
                if ev["id"] in state["applied_events"]:
                    continue
                if not self.adapter.handles(ev["type"]):
                    state["applied_events"][ev["id"]] = "not_handled"
                    continue
                out = self._process(state, run, report, max_attempts, ev["id"], "outbound", ev,
                                    lambda e=ev: self.adapter.describe_event(e), lambda e=ev: self.adapter.apply_event(e, run))
                if out == "retry":
                    report.outbound["retrying"] += 1
                    return
                report.outbound[out] += 1
                state["applied_events"][ev["id"]] = out
                self.store.save(state)
            if page.get("next_cursor"):
                state["events_cursor"] = page["next_cursor"]
            self.store.save(state)
            if not page.get("has_more") or not page["data"]:
                return

    def _inbound(self, state: dict[str, Any], run: RunContext, report: RunReport, max_attempts: int, page_size: int) -> None:
        for kind in self.adapter.pull_kinds():
            while True:
                since = state["pull_cursors"].get(kind)
                try:
                    records = self.adapter.pull(kind, since, page_size)
                except TransientProblem:
                    report.inbound["retrying"] += 1
                    return
                fresh = [r for r in records if not (since and r["version"] == since["modified"] and r["id"] in since["names"])]
                if not fresh:
                    break
                for rec in fresh:
                    describe = {"document_type": self.adapter.document_type_of(rec["kind"]), "related": []}
                    if rec.get("document_number"):
                        describe["document_number"] = rec["document_number"]
                    out = self._process(state, run, report, max_attempts, f"{rec['id']}@{rec['version']}", "inbound", rec.get("raw"),
                                        lambda d=describe: d, lambda r=rec: self.adapter.apply_record(r, run))
                    if out == "retry":
                        report.inbound["retrying"] += 1
                        return
                    report.inbound[out] += 1
                    cur = state["pull_cursors"].get(kind)
                    if cur and cur["modified"] == rec["version"]:
                        cur["names"].append(rec["id"])
                    else:
                        state["pull_cursors"][kind] = {"modified": rec["version"], "names": [rec["id"]]}
                    self.store.save(state)
                if len(records) < page_size:
                    break

    def _process(self, state: dict[str, Any], run: RunContext, report: RunReport, max_attempts: int, mid: str, direction: str, raw: Any,
                 describe: Callable[[], dict[str, Any]], apply: Callable[[], dict[str, Any]]) -> str:
        sha = sha256_hex(json.dumps(raw, sort_keys=True, default=str))
        msg = state["messages"].get(mid) or {"id": mid, "direction": direction, "sha256": sha, "state": "received", "attempts": 0}
        msg["attempts"] += 1
        msg["sha256"], msg["updated_at"] = sha, _now()
        state["messages"][mid] = msg
        started, t0 = _now(), time.monotonic()
        prob: dict[str, Any] | None = None
        result: str
        try:
            outcome = apply()
            msg["state"] = ("delivered" if direction == "outbound" else "applied") if outcome.get("state") == "applied" else "skipped"
            if outcome.get("dropped"):
                msg["dropped_fields"] = outcome["dropped"]
            msg.pop("last_error", None)
            result = outcome.get("state", "applied")
        except ConnectorStopped:
            raise
        except TransientProblem as e:
            msg["last_error"] = str(e)[:1000]
            prob = {"code": "connector_unavailable", "source": e.source, "detail": str(e)[:1000], **({"source_code": e.source_code} if e.source_code else {})}
            if e.held:
                msg["attempts"] -= 1  # not an attempt: held by the spending cap, never dead-lettered
                msg["state"], result = "failed", "retry"
            elif msg["attempts"] < max_attempts:
                msg["state"], result = "failed", "retry"
            else:
                msg["state"], result = "dead_lettered", "failed"
                if self.record_messages:
                    report.exceptions += 1
                else:
                    self._report(state, mid, direction, describe(), msg, [ProblemDetail("connector_unavailable", "transport", e.source,
                                 f"Gave up after {msg['attempts']} attempts: {e}", e.source_code)], report)
        except IntegrationProblem as e:
            msg["state"], msg["last_error"], result = "failed", str(e)[:1000], "failed"
            p = e.primary
            prob = {"code": p.code, "source": p.source, "detail": p.detail[:1000], **({"source_code": p.source_code} if p.source_code else {})}
            self._report(state, mid, direction, describe(), msg, e.problems, report)
        except Exception as e:  # noqa: BLE001 - a bug in the connector: still never silent
            msg["state"], msg["last_error"], result = "failed", repr(e)[:1000], "failed"
            prob = {"code": "other", "source": "connection", "detail": f"The connector failed: {e}"[:1000]}
            self._report(state, mid, direction, describe(), msg, [ProblemDetail("other", "map", "connection", f"The connector failed: {e}")], report)
        if self.record_messages:
            self._record(msg, raw if direction == "outbound" else None, describe(), result, started, (time.monotonic() - t0) * 1000, prob, run)
        return result

    def _report(self, state: dict[str, Any], mid: str, direction: str, d: dict[str, Any], msg: dict[str, Any], problems: list[ProblemDetail],
                report: RunReport) -> None:
        p = problems[0]
        dedup = f"{mid}|{msg['sha256']}|{p.code}|{p.field or ''}"
        if dedup in state["reported_exceptions"]:
            return
        detail = p.detail if len(problems) == 1 else f"{len(problems)} problems. " + " ".join(f"{i + 1}. {(x.field + ': ') if x.field else ''}{x.detail}" for i, x in enumerate(problems))
        body: dict[str, Any] = {"connection_id": self.gateway.connection_id, "direction": direction, "document_type": d.get("document_type", "other"),
                                "stage": p.stage, "code": p.code, "detail": detail[:1000], "source": p.source,
                                "related": [r for r in d.get("related", []) if re.fullmatch(r"[a-z]{2,4}_[0-9A-HJKMNP-TV-Z]{26}", r)][:20],
                                "message_ref": {"id": mid[:200], "sha256": msg["sha256"]}}
        if d.get("document_number"):
            body["document_number"] = d["document_number"][:100]
        if p.source_code:
            body["source_code"] = p.source_code[:100]
        x = self.gateway.report_exception(body, idempotency_key(self.adapter.system, self.adapter.store, f"exception:{sha256_hex(dedup)}", "report"))
        state["reported_exceptions"][dedup] = x["id"]
        report.exceptions += 1

    def _record(self, msg: dict[str, Any], event: dict[str, Any] | None, d: dict[str, Any], result: str, started: str, latency: float,
                prob: dict[str, Any] | None, run: RunContext) -> None:
        state_map = {"dead_lettered": "failed", "replay": "failed"}
        body: dict[str, Any] = {"connection_id": self.gateway.connection_id, "external_id": msg["id"][:200], "direction": msg["direction"],
                                "sha256": msg["sha256"], "state": state_map.get(msg["state"], msg["state"]), "document_type": d.get("document_type", "other"),
                                "dropped_fields": msg.get("dropped_fields", [])}
        if d.get("document_number"):
            body["document_number"] = d["document_number"][:100]
        if msg.get("last_error"):
            body["last_error"] = msg["last_error"][:1000]
        if event:
            if re.fullmatch(r"evt_[0-9A-HJKMNP-TV-Z]{26}", event.get("id", "")):
                body["event_id"] = event["id"]
            if event.get("tubebecorrelationid"):
                body["correlation_id"] = event["tubebecorrelationid"][:100]
            if re.fullmatch(r"trd_[0-9A-HJKMNP-TV-Z]{26}", event.get("tubebetradeid") or ""):
                body["trade_id"] = event["tubebetradeid"]
        key = lambda step: idempotency_key("tubebe-connect", self.gateway.connection_id, sha256_hex(msg["id"]), f"{step}:{msg['attempts']}")  # noqa: E731
        try:
            saved = self.gateway.record_message(body, key("message"))
            attempt: dict[str, Any] = {"backend": self.backend, "started_at": started, "latency_ms": max(0, min(86_400_000, round(latency))),
                                       "outcome": "succeeded" if result in ("applied", "skipped") else "retrying" if result == "retry" else "failed"}
            if attempt["outcome"] != "succeeded":
                attempt["problem"] = {k: v for k, v in (prob or {"code": "other", "source": "connection"}).items() if k in ("code", "source", "source_code", "detail")}
                if msg["state"] == "dead_lettered":
                    attempt["final"] = True
            self.gateway.record_attempt(saved["id"], attempt, key("attempt"))
        except ConnectorStopped:
            raise
        except Exception as e:  # noqa: BLE001
            run.log(f"could not record message {msg['id']} on Tubebe: {e}")
