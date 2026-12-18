# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The runner, keys, stock of record, manifest, mapping runtime, engine details and the scaffold."""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tubebe_connect import (ConnectorStopped, Engine, IntegrationProblem, MappingRuntime, MemoryStore, RefusedError, Runner,  # noqa: E402
                            TransientProblem, dumps, idempotency_key, is_critical, operation_id, parse_json, problem, run_dir, stock_authority,
                            validate_manifest)
from tubebe_connect.cli import main, scaffold  # noqa: E402
from tubebe_connect.connect import Gateway  # noqa: E402
from tubebe_connect.mapping import round_decimal, tokens  # noqa: E402

# The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform repository
# only; in the public SDK repository they are skipped.
PLATFORM_ONLY = unittest.skipUnless(
    os.path.isdir(os.path.join(os.path.dirname(__file__), "..", "..", "..", "internal", "connectkit")),
    "needs the Tubebe platform repository's connector test data")

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
CON = "con_01M6XE64S4HX14BKXDWQ3JH8RS"


class FakeGateway(Gateway):
    def __init__(self) -> None:
        super().__init__(client=None, connection_id=CON)
        self.events: list[dict] = []
        self.exceptions: list[dict] = []
        self.syncs: list[tuple] = []
        self.messages: dict[str, dict] = {}
        self.attempts: list[dict] = []
        self.replays: list[str] = []
        self.kit_on = True

    def gate(self) -> dict:
        if not self.kit_on:
            raise ConnectorStopped("kit_disabled", "GET /connections answered 404")
        return {"id": CON, "status": "active"}

    def events_page(self, cursor, limit=100):
        start = int(cursor or 0)
        data = self.events[start:start + limit]
        return {"data": data, "next_cursor": str(start + len(data)), "has_more": start + len(data) < len(self.events)}

    def get_event(self, event_id):
        return next(e for e in self.events if e["id"] == event_id)

    def report_sync(self, status, at=None, latency_ms=None):
        self.syncs.append((status, latency_ms))

    def report_exception(self, body, key):
        self.exceptions.append(body)
        return {"id": f"ixc_{len(self.exceptions)}"}

    def record_message(self, body, key):
        m = {**self.messages.get(body["external_id"], {"id": f"imsg_{len(self.messages)}"}), **body}
        self.messages[body["external_id"]] = m
        return m

    def record_attempt(self, message_id, body, key):
        self.attempts.append(body)
        return {}

    def messages_in_state(self, state, limit=100):
        return [{"external_id": i, "direction": "outbound"} for i in self.replays]


def event(n: int) -> dict:
    return {"id": f"evt_{str(n).zfill(26)}", "type": "order.created", "tubebecorrelationid": f"corr-{n}", "tubebetradeid": f"trd_{str(n).zfill(26)}",
            "data": {"object": {"id": f"ord_{n}", "number": f"PO-{n}"}}}


class Scripted:
    system, store = "test-erp", "site"

    def __init__(self) -> None:
        self.script: dict = {}
        self.applied: list[str] = []

    def connect(self): return {}
    def capabilities(self): return {}
    def health(self): return {"ok": True}
    def handles(self, t): return True

    def apply_event(self, e, run):
        if e["id"] in self.script:
            return self.script[e["id"]]()
        self.applied.append(e["id"])
        return {"state": "applied"}

    def describe_event(self, e): return {"document_type": "order", "document_number": e["data"]["object"]["number"], "related": []}
    def pull_kinds(self): return []
    def pull(self, k, s, n): return []
    def apply_record(self, r, run): return {"state": "skipped"}
    def document_type_of(self, k): return "other"


def raise_(e):
    raise e


class RunnerTests(unittest.TestCase):
    def test_once_reported_retried_dead_lettered(self) -> None:
        gw, ad = FakeGateway(), Scripted()
        gw.events = [event(1), event(2), event(3)]
        ad.script[event(2)["id"]] = lambda: raise_(problem("unsupported_field", "no note field", field="lines[0].note"))
        ad.script[event(3)["id"]] = lambda: raise_(TransientProblem("busy", source="source_system", source_code="503"))
        r = Runner(ad, gw, MemoryStore())
        first = r.run(max_attempts=2)
        self.assertEqual(ad.applied, [event(1)["id"]])
        self.assertEqual((first.outbound["failed"], first.outbound["retrying"]), (1, 1))
        r.run(max_attempts=2)
        self.assertEqual([x["code"] for x in gw.exceptions], ["unsupported_field", "connector_unavailable"])
        self.assertEqual(gw.exceptions[1]["source"], "source_system")
        self.assertTrue(all(s[1] is not None and s[1] >= 0 for s in gw.syncs))

    def test_kit_off(self) -> None:
        gw, ad = FakeGateway(), Scripted()
        gw.kit_on, gw.events = False, [event(1)]
        self.assertIn("404", Runner(ad, gw, MemoryStore()).run().stopped or "")
        self.assertEqual(ad.applied, [])

    def test_messages_recorded_and_replay(self) -> None:
        gw, ad = FakeGateway(), Scripted()
        gw.events = [event(1)]
        ad.script[event(1)["id"]] = lambda: raise_(problem("other", "no customer"))
        r = Runner(ad, gw, MemoryStore(), record_messages=True, backend="test-erp:orders")
        r.run()
        m = gw.messages[event(1)["id"]]
        self.assertEqual((m["state"], m["correlation_id"], m["trade_id"]), ("failed", "corr-1", f"trd_{'1'.zfill(26)}"))
        self.assertEqual(gw.attempts[0]["outcome"], "failed")
        del ad.script[event(1)["id"]]
        gw.replays = [event(1)["id"]]
        r.run()
        self.assertEqual(ad.applied, [event(1)["id"]])
        self.assertEqual(gw.messages[event(1)["id"]]["state"], "delivered")

    def test_dead_letter_left_to_tubebe(self) -> None:
        gw, ad = FakeGateway(), Scripted()
        gw.events = [event(1)]
        ad.script[event(1)["id"]] = lambda: raise_(TransientProblem("down", source="source_system"))
        r = Runner(ad, gw, MemoryStore(), record_messages=True)
        r.run(max_attempts=2)
        r.run(max_attempts=2)
        self.assertTrue(gw.attempts[-1].get("final"))
        self.assertEqual(gw.exceptions, [])


class PieceTests(unittest.TestCase):
    def test_keys(self) -> None:
        self.assertEqual(idempotency_key("odoo", "db1", "sale.order/42", "2026-11-08 10:00:00"), "odoo:db1:sale.order_42:2026-11-08_10:00:00")
        self.assertTrue(idempotency_key("odoo", "db1", "x" * 300, "1").startswith("odoo:h:"))
        self.assertLessEqual(len(operation_id("odoo", "db1", "y" * 200, "1")), 128)

    def test_stock_authority(self) -> None:
        ext = {"stock_of_record": "external", "stock_of_record_status": "active", "stock_of_record_config": {"connection_id": CON}}
        self.assertTrue(stock_authority(ext, CON)[0])
        self.assertFalse(stock_authority({**ext, "stock_of_record_status": "switching"}, CON)[0])
        self.assertFalse(stock_authority({}, CON)[0])
        self.assertFalse(stock_authority(ext, "con_01M6XE64S4HX14BKXDWQ3JH8RT")[0])

    @PLATFORM_ONLY
    def test_manifest(self) -> None:
        with open(os.path.join(REPO, "internal", "connectkit", "catalogue", "testdata", "connectors", "acme-erp", "1.1.0.json"), encoding="utf-8") as fh:
            good = json.load(fh)
        self.assertEqual(validate_manifest(good), [])
        bad = {**good, "documents": [{**good["documents"][0], "document": "payment"}], "deprecated_at": "2026-07-01", "expires_at": "2027-01-01", "extra": 1}
        codes = validate_manifest(bad)
        for want in [("documents[0].document", "unknown_value"), ("expires_at", "at_least_12_months_after_deprecated_at"), ("extra", "unknown_field")]:
            self.assertIn(want, codes)

    @PLATFORM_ONLY
    def test_runtime(self) -> None:
        rt = MappingRuntime.from_dir(os.path.join(REPO, "internal", "connectkit", "mapping", "testdata", "templates"))
        self.assertEqual(rt.refs(), ["test/order-response/out@1.0.0"])
        with self.assertRaises(ValueError):
            rt.get("test/order-response/out@latest")
        with self.assertRaises(IntegrationProblem) as cm:
            rt.map("test/order-response/out@1.0.0", {"order": {"number": "PO-1", "lines": []}, "colour": "red"})
        p = next(x for x in cm.exception.problems if x.field == "colour")
        self.assertEqual((p.code, p.source_code), ("unsupported_field", "undeclared_field"))

    def test_engine_details(self) -> None:
        e = Engine()
        t = e.load('{"format": "tubebe.mapping/1", "id": "test/x/out", "version": "1.0.0", "canonical": {"document": "order", "triggers": ["order.created"]},'
                   ' "target": {"standard": "t", "document": "D"}, "fields": [{"target": "n", "source": "number", "disposition": "mapped", "class": "C2"},'
                   ' {"target": "lines", "each": "lines", "fields": [{"target": "q", "source": "quantity", "disposition": "mapped", "class": "C2"},'
                   ' {"source": "note", "disposition": "unsupported", "reason": "no notes"}]}]}')
        ok = e.run(t, '{"number": "PO-1", "lines": [{"quantity": 2.50, "note": "x"}]}', allow_partial=True)
        self.assertEqual(dumps(ok.output), '{"lines":[{"q":2.50}],"n":"PO-1"}')
        self.assertEqual(ok.dropped_fields, ["lines[0].note"])
        with self.assertRaises(RefusedError) as cm:
            e.run(t, '{"number": "PO-1", "lines": [], "kra_pin": "P051234567X"}')
        self.assertTrue(cm.exception.refusals[0].critical)
        self.assertEqual(tokens("cbc:DocumentCurrencyCode"), ["document", "currency", "code"])
        self.assertTrue(is_critical("product_uom_qty"))
        self.assertEqual(round_decimal([parse_json('"2.345"')], {}), "2.35")
        self.assertEqual(round_decimal(["-0.001"], {}), "-0.00")

    def test_scaffold(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(["init", "acme-erp", "--dir", d], out=lambda s: None), 0)
            reports = run_dir(os.path.join(d, "templates"))
            self.assertTrue(len(reports) == 1 and reports[0].passed, reports[0].failures if reports else "none")
            with open(os.path.join(d, "manifest.json"), encoding="utf-8") as fh:
                self.assertEqual(validate_manifest(json.load(fh)), [])
            self.assertEqual(main(["test", os.path.join(d, "templates")], out=lambda s: None), 0)
            self.assertEqual(main(["manifest", os.path.join(d, "manifest.json")], out=lambda s: None), 0)
            self.assertEqual(main(["init", "acme-erp", "--dir", d], out=lambda s: None), 1)
        with self.assertRaises(ValueError):
            scaffold("Acme ERP")


if __name__ == "__main__":
    unittest.main()


class RetryAfterPacing(unittest.TestCase):
    """CC-21: after a 429 nothing at all is sent until its Retry-After has passed (ERPNext certification run 5)."""

    def test_holds_every_request_after_a_429(self) -> None:
        from tubebe_connect.connect import RETRY_AFTER_CAP_SECONDS, retry_after_seconds

        class Resp:
            def __init__(self, status: int, headers: dict) -> None:
                self.status_code, self.headers, self.content = status, headers, b""

        clock = [100.0]
        waits: list[float] = []
        sent: list[tuple[float, str]] = []
        answers = [Resp(429, {"Retry-After": "2"}), Resp(200, {}), Resp(200, {})]

        class Http:
            def request(self, method: str, path: str, **_: object) -> Resp:
                sent.append((clock[0], path))
                return answers.pop(0)

        class Client:
            def get_httpx_client(self) -> Http:
                return Http()

        g = Gateway(Client(), CON)
        g._clock = lambda: clock[0]

        def sleep(s: float) -> None:
            waits.append(s)
            clock[0] += s

        g._sleep = sleep
        # A stand-in for the tubebe SDK's errors, so the test runs without the SDK installed (as in CI).
        import types
        from unittest import mock

        class ApiError(Exception):
            def __init__(self, status: int, code: str) -> None:
                super().__init__(f"{status} {code}")
                self.status, self.code, self.detail, self.errors = status, code, None, []

            @classmethod
            def from_response(cls, resp: Resp) -> "ApiError":
                return cls(resp.status_code, "rate_limited" if resp.status_code == 429 else "error")

        fake = types.ModuleType("tubebe")
        fake.ApiError, fake.NetworkError = ApiError, type("NetworkError", (Exception,), {})  # type: ignore[attr-defined]
        with mock.patch.dict(sys.modules, {"tubebe": fake}):
            with self.assertRaises(TransientProblem):
                g.request("PATCH", "/offers/ofr_1")
            clock[0] += 0.013
            g.request("PATCH", f"/connections/{CON}")
            g.request("GET", "/events")
        self.assertEqual(len(waits), 1)
        self.assertAlmostEqual(waits[0], 1.987, places=6)
        self.assertEqual([p for _, p in sent], ["/v1/offers/ofr_1", f"/v1/connections/{CON}", "/v1/events"])
        self.assertIsNone(retry_after_seconds("soon"))
        self.assertEqual(retry_after_seconds("3"), 3.0)
        self.assertEqual(RETRY_AFTER_CAP_SECONDS, 300.0)


class RequestIdLogging(unittest.TestCase):
    """CC-07: every problem answer is logged with its X-Request-Id, and the problem names it (ERPNext run 7)."""

    def test_logs_and_names_the_request(self) -> None:
        import types
        from unittest import mock

        from tubebe_connect.connect import answer_line

        class Resp:
            status_code, headers, content = 503, {"X-Request-Id": "req_9"}, b""

        class Http:
            def request(self, method: str, path: str, **_: object) -> Resp:
                return Resp()

        class Client:
            def get_httpx_client(self) -> Http:
                return Http()

        class ApiError(Exception):
            def __init__(self, status: int, code: str, request_id: str) -> None:
                super().__init__(f"{status} {code}")
                self.status, self.code, self.detail, self.errors, self.request_id = status, code, None, [], request_id

            @classmethod
            def from_response(cls, resp: Resp) -> "ApiError":
                return cls(resp.status_code, "upstream_unavailable", resp.headers["X-Request-Id"])

        said: list[str] = []
        g = Gateway(Client(), CON, log=said.append)
        fake = types.ModuleType("tubebe")
        fake.ApiError, fake.NetworkError = ApiError, type("NetworkError", (Exception,), {})  # type: ignore[attr-defined]
        with mock.patch.dict(sys.modules, {"tubebe": fake}):
            with self.assertRaises(TransientProblem) as caught:
                g.request("GET", "/events", params={"cursor": "x"})
        self.assertIn("(X-Request-Id req_9)", str(caught.exception))
        self.assertEqual(said, ["Tubebe answered 503 upstream_unavailable to GET /v1/events (X-Request-Id req_9)"])
        self.assertEqual(answer_line("GET", "/v1/events?cursor=x", 500, "Not A Code", "a b <c>"), "Tubebe answered 500 http_500 to GET /v1/events (X-Request-Id unreadable)")
