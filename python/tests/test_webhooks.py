# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Webhook verification and typed events. The vectors (contract/webhook-vectors.json) are made by the API's own
signer and envelope, so this verifier cannot drift from the server. The TypeScript SDK runs the same vectors.
"""

from __future__ import annotations

import datetime
import hashlib
import hmac
import importlib.util
import json
import pathlib
import re
import time
from typing import Any

import pytest

import tubebe
from tubebe import events
from tubebe.models import Order

# contract/ sits beside python/, in the platform repository (sdk/) and in the public SDK repository alike.
VECTORS: dict[str, Any] = json.loads(
    (pathlib.Path(__file__).parents[2] / "contract" / "webhook-vectors.json").read_text(encoding="utf-8")
)
# The platform repository's root: two checks below compare the SDK with files that are only there.
ROOT = pathlib.Path(__file__).parents[3]
CATALOGUE = ROOT / "api" / "events" / "catalogue.yaml"
PORTAL_EXAMPLE = ROOT / "web" / "apps" / "developers" / "examples" / "verify_webhook_sdk.py"
CASES: list[dict[str, Any]] = VECTORS["cases"]
SIGNED = next(c for c in CASES if c["name"] == "one secret")


def test_the_vectors_cover_every_outcome() -> None:
    outcomes = {c["expect"] for c in CASES}
    assert {
        "valid",
        "missing_header",
        "malformed_header",
        "no_signature",
        "signature_mismatch",
        "timestamp_outside_tolerance",
        "invalid_event",
    } <= outcomes
    assert VECTORS["default_tolerance_seconds"] == tubebe.webhooks.DEFAULT_TOLERANCE_SECONDS == 300


@pytest.mark.parametrize("case", CASES, ids=[c["name"] for c in CASES])
def test_vector(case: dict[str, Any]) -> None:
    raw = case["body"].encode("utf-8")
    secrets: str | list[str] = case["secrets"][0] if len(case["secrets"]) == 1 else case["secrets"]
    kwargs: dict[str, Any] = {"now": case["now"]}
    if "tolerance_seconds" in case:
        kwargs["tolerance"] = case["tolerance_seconds"]
    # Raw bytes, a bytearray and the text all verify alike.
    for body in (raw, bytearray(raw), case["body"]):
        if case["expect"] == "valid":
            event = tubebe.verify_webhook(body, case["header"], secrets, **kwargs)
            assert event.id == json.loads(case["body"])["id"]
            if case.get("event_type") == "unknown":
                assert isinstance(event, tubebe.UnknownEvent)
            else:
                assert event.type == case["event_type"]
                assert not isinstance(event, tubebe.UnknownEvent)
        else:
            with pytest.raises(tubebe.WebhookVerificationError) as err:
                tubebe.verify_webhook(body, case["header"], secrets, **kwargs)
            assert err.value.code == case["expect"]
            assert isinstance(err.value, tubebe.TubebeError)


def test_a_valid_order_accepted_is_an_order() -> None:
    event = tubebe.verify_webhook(
        SIGNED["body"].encode("utf-8"), SIGNED["header"], SIGNED["secrets"], now=SIGNED["now"]
    )
    assert isinstance(event, events.OrderAcceptedEvent)
    order: Order = event.data.object
    assert order.status == "accepted"
    assert order.lines[0].quantity.value == "10"
    assert order.acceptance_note == "Nairobi – Mombasa, 10 × crates ✓"
    assert event.time == datetime.datetime(2026, 9, 30, 13, 19, 58, tzinfo=datetime.UTC)
    assert event.tubebetradeid == "trd_01J9Z3K8Q4W7T2M5N6P8R0S1V4"
    assert event.raw["id"] == event.id
    match event:
        case events.OrderAcceptedEvent():
            assert event.data.object.id.startswith("ord_")
        case _:
            pytest.fail("match did not narrow")


def _header(body: bytes, secret: str, t: int) -> str:
    return f"t={t},v1=" + hmac.new(secret.encode(), f"{t}.".encode() + body, hashlib.sha256).hexdigest()


def test_the_default_tolerance_is_five_minutes_either_way() -> None:
    body, secret, t = SIGNED["body"].encode(), SIGNED["secrets"][0], 1_790_000_000
    tubebe.verify_webhook(body, _header(body, secret, t), secret, now=t + 300)
    tubebe.verify_webhook(body, _header(body, secret, t), secret, now=t - 300)
    with pytest.raises(tubebe.WebhookVerificationError, match="more than 300 s") as err:
        tubebe.verify_webhook(body, _header(body, secret, t), secret, now=t + 301)
    assert err.value.code == "timestamp_outside_tolerance"
    fresh = int(time.time())
    tubebe.verify_webhook(body, _header(body, secret, fresh), secret)  # the real clock
    with pytest.raises(tubebe.WebhookVerificationError):
        tubebe.verify_webhook(body, _header(body, secret, fresh - 3600), secret)


def test_the_signature_is_checked_before_the_timestamp() -> None:
    with pytest.raises(tubebe.WebhookVerificationError) as err:
        tubebe.verify_webhook(SIGNED["body"], SIGNED["header"], "whsec_other", now=SIGNED["now"] + 3600)
    assert err.value.code == "signature_mismatch"
    m = re.search(r"t=(\d+)", SIGNED["header"])
    assert m and err.value.timestamp == int(m.group(1))


def test_secrets_are_required() -> None:
    bad_secrets: list[str | list[str]] = [[], "", [""]]
    for bad in bad_secrets:
        with pytest.raises(ValueError):
            tubebe.verify_webhook(SIGNED["body"], SIGNED["header"], bad)
    with pytest.raises(ValueError):
        tubebe.verify_webhook(SIGNED["body"], SIGNED["header"], "whsec_x", tolerance=-1)


def test_parse_signature_header() -> None:
    assert tubebe.webhooks.parse_signature_header("t=12,v1=aa, v1=bb,v2=cc") == (12, ["aa", "bb"])
    with pytest.raises(tubebe.WebhookVerificationError):
        tubebe.webhooks.parse_signature_header(None)


def test_parse_event_unknown_and_invalid() -> None:
    base = json.loads(SIGNED["body"])
    unknown = tubebe.parse_event({**base, "type": "thing.happened"})
    assert isinstance(unknown, tubebe.UnknownEvent) and unknown.data.object["status"] == "accepted"
    assert isinstance(tubebe.parse_event({**base, "tubebeschemaversion": "2"}), tubebe.UnknownEvent)
    old = {k: v for k, v in base.items() if k != "tubebeschemaversion"}  # stored before the extension: version 1
    assert isinstance(tubebe.parse_event(old), events.OrderAcceptedEvent)
    # An item of GET /events, as the generated client returns it.
    assert isinstance(tubebe.parse_event(tubebe.models.Event.from_dict(base)), events.OrderAcceptedEvent)
    broken = {**base, "data": {"object": {"id": "ord_x"}}}  # not an Order
    for bad in (b"not json", "[]", b"\xff\xfe", {**base, "specversion": "0.3"}, {**base, "data": {}}, broken):
        with pytest.raises(tubebe.WebhookVerificationError) as err:
            tubebe.parse_event(bad)
        assert err.value.code == "invalid_event"


def test_untyped_objects_stay_dicts() -> None:
    spec = events.EVENTS["webhook_endpoint.test"]
    base = json.loads(SIGNED["body"])
    event = tubebe.parse_event({**base, "type": "webhook_endpoint.test", "tubebeschemaversion": str(spec.schema_version)})
    assert isinstance(event, events.WebhookEndpointTestEvent)
    assert isinstance(event.data.object, dict)


@pytest.mark.skipif(not CATALOGUE.is_file(), reason="the event catalogue is in the platform repository only")
def test_the_event_types_are_the_catalogue() -> None:
    text = CATALOGUE.read_text(encoding="utf-8").split("\nplanned:")[0]
    entries = re.findall(r"^\s*-\s*\{?type:\s*([a-z_]+\.[a-z_]+)(.*)$", text, re.M)
    # public: false (the API exposure policy): the server emits it, the public SDK never names it (one-line entries;
    # api/scripts/check_catalogue.py reads the YAML itself and checks events.py too).
    hidden = [t for t, rest in entries if re.search(r"\bpublic: false\b", rest)]
    types = [t for t, rest in entries if not re.search(r"\bpublic: false\b", rest)]
    assert hidden
    assert list(events.EVENT_TYPES) == types == list(events.EVENTS)
    for t in hidden:
        assert t not in events.EVENTS
        assert isinstance(tubebe.parse_event({**json.loads(SIGNED["body"]), "type": t}), tubebe.UnknownEvent)
    for t, spec in events.EVENTS.items():
        assert f"'{t}'" in str(spec.cls.__dataclass_fields__["type"].type).replace('"', "'")
        assert spec.schema_version >= 1


@pytest.mark.skipif(not PORTAL_EXAMPLE.is_file(), reason="the portal example is in the platform repository only")
def test_the_developer_portal_example_runs_the_vectors() -> None:
    """web/apps/developers/examples/verify_webhook_sdk.py, shown on the portal's Events page, gives every vector's
    outcome with this SDK."""
    spec = importlib.util.spec_from_file_location("verify_webhook_sdk", PORTAL_EXAMPLE)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for case in CASES:
        if "tolerance_seconds" in case:
            continue  # the example keeps the default tolerance
        status, summary = module.receive(case["body"].encode("utf-8"), case["header"], case["secrets"], case["now"])
        if case["expect"] == "valid":
            assert status == 204, case["name"]
        else:
            assert (status, summary) == (400, case["expect"]), case["name"]
    got = module.receive(SIGNED["body"].encode("utf-8"), SIGNED["header"], SIGNED["secrets"], SIGNED["now"])
    assert got == (204, "order ord_01J9Z3K8Q4W7T2M5N6P8R0S1V3 accepted")
