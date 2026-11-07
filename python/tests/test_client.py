# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Unit tests of the hand-written layer: tokens, Idempotency-Key, retries, errors, pagination. No network."""

from __future__ import annotations

import asyncio
import json
from collections.abc import Callable
from typing import Any

import httpx
import pytest

import tubebe
from tubebe._transport import PERMANENT_PROBLEMS, is_transient, parse_retry_after
from tubebe.api.commerce import list_orders
from tubebe.api.network import create_location, get_location, get_own_organization, update_location
from tubebe.models import LocationCreate, LocationUpdate, Order

TOKEN_URL = "https://auth.test/token"
BASE = "https://api.test/v1"
ORG = {
    "id": "org_01J9Z3K8Q4W7T2M5N6P8R0S1V3",
    "object": "organization",
    "legal_name": "Acme",
    "country": "KE",
    "access_tier": "verified",
    "verification_status": "verified",
    "created_at": "2026-10-01T08:30:00Z",
}
LOCATION = {
    "id": "loc_01J9Z3K8Q4W7T2M5N6P8R0S1V3",
    "object": "location",
    "organization_id": "org_01J9Z3K8Q4W7T2M5N6P8R0S1V3",
    "name": "Shop",
    "kind": "store",
    "created_at": "2026-10-01T08:30:00Z",
}


class Fake:
    """A fake API and token endpoint behind httpx.MockTransport; records API requests in order."""

    def __init__(self, api: Callable[[httpx.Request], httpx.Response], expires_in: int = 300, token_status: int = 200):
        self.api = api
        self.calls: list[httpx.Request] = []
        self.tokens = 0
        self.expires_in = expires_in
        self.token_status = token_status

    def __call__(self, request: httpx.Request) -> httpx.Response:
        if str(request.url) == TOKEN_URL:
            self.tokens += 1
            if self.token_status != 200:
                return httpx.Response(self.token_status, json={"error": "invalid_client", "error_description": "bad"})
            return httpx.Response(200, json={"access_token": f"tok-{self.tokens}", "expires_in": self.expires_in})
        request.read()
        # A copy: the transport reuses the request object across attempts.
        self.calls.append(httpx.Request(request.method, request.url, headers=request.headers.copy(), content=request.content))
        return self.api(request)

    def client(self, **kw: Any) -> tubebe.AuthenticatedClient:
        mock = httpx.MockTransport(self)
        return tubebe.connect(
            client_id="c",
            client_secret="s",
            base_url=BASE,
            token_url=TOKEN_URL,
            transport=mock,
            async_transport=mock,
            retry=tubebe.RetryPolicy(base_delay=0.001, max_delay=0.002),
            **kw,
        )


def problem(status: int, code: str, headers: dict[str, str] | None = None, **extra: Any) -> httpx.Response:
    body = {"type": f"https://developers.tubebe.africa/errors/{code}", "title": code, "status": status, "code": code}
    return httpx.Response(
        status, content=json.dumps({**body, **extra}), headers={"Content-Type": "application/problem+json", **(headers or {})}
    )


def test_client_credentials_token_cached_and_sent() -> None:
    fake = Fake(lambda r: httpx.Response(200, json=ORG))
    tb = fake.client()
    org = get_own_organization.sync(client=tb)
    get_own_organization.sync(client=tb)
    assert org is not None and org.id == ORG["id"]
    assert fake.tokens == 1
    assert fake.calls[0].headers["Authorization"] == "Bearer tok-1"
    assert fake.calls[0].headers["User-Agent"].startswith("tubebe-sdk-python/")


def test_token_refreshed_before_expiry() -> None:
    fake = Fake(lambda r: httpx.Response(200, json=ORG), expires_in=0)
    tb = fake.client()
    get_own_organization.sync(client=tb)
    get_own_organization.sync(client=tb)
    assert fake.tokens == 2


def test_401_gets_a_new_token_once() -> None:
    answers = iter([problem(401, "unauthorized"), httpx.Response(200, json=ORG)])
    fake = Fake(lambda r: next(answers))
    assert get_own_organization.sync(client=fake.client()) is not None
    assert [c.headers["Authorization"] for c in fake.calls] == ["Bearer tok-1", "Bearer tok-2"]


def test_token_refusal_is_authentication_error() -> None:
    fake = Fake(lambda r: httpx.Response(200, json=ORG), token_status=401)
    with pytest.raises(tubebe.AuthenticationError) as info:
        get_own_organization.sync(client=fake.client())
    assert info.value.error == "invalid_client" and info.value.status == 401


def test_post_gets_one_idempotency_key_for_all_retries() -> None:
    answers = iter([problem(503, "unavailable"), problem(502, "bad_gateway"), httpx.Response(201, json=LOCATION)])
    fake = Fake(lambda r: next(answers))
    loc = create_location.sync(client=fake.client(), body=LocationCreate(name="Shop", kind="store"))
    assert loc is not None and loc.id == LOCATION["id"]
    keys = {c.headers["Idempotency-Key"] for c in fake.calls}
    assert len(fake.calls) == 3 and len(keys) == 1
    assert len(keys.pop()) == 36
    assert len({c.content for c in fake.calls}) == 1


def test_callers_idempotency_key_is_kept_and_replay_visible() -> None:
    fake = Fake(lambda r: httpx.Response(201, json=LOCATION, headers={"Idempotent-Replayed": "true"}))
    tb = fake.client()
    resp = create_location.sync_detailed(
        client=tb, body=LocationCreate(name="Shop", kind="store"), idempotency_key="draft-42-confirm"
    )
    create_location.sync(client=tb, body=LocationCreate(name="Shop", kind="store"))
    create_location.sync(client=tb, body=LocationCreate(name="Shop", kind="store"))
    assert fake.calls[0].headers["Idempotency-Key"] == "draft-42-confirm"
    assert fake.calls[1].headers["Idempotency-Key"] != fake.calls[2].headers["Idempotency-Key"]
    assert tubebe.was_replayed(resp)


def test_etag_and_rate_limit_read_the_declared_headers() -> None:
    headers = {
        "ETag": '"v3"',
        "RateLimit-Limit": "40",
        "RateLimit-Remaining": "39",
        "RateLimit-Reset": "1",
        "RateLimit-Policy": "40;w=1;burst=40;rate=20",
    }
    fake = Fake(lambda r: httpx.Response(200, json=LOCATION, headers=headers))
    resp = get_location.sync_detailed("loc_1", client=fake.client())
    assert tubebe.etag(resp) == '"v3"'
    assert tubebe.rate_limit(resp) == tubebe.RateLimit(limit=40, remaining=39, reset=1, policy="40;w=1;burst=40;rate=20")
    assert not tubebe.was_replayed(resp)
    bare = get_location.sync_detailed("loc_1", client=Fake(lambda r: httpx.Response(200, json=LOCATION)).client())
    assert tubebe.etag(bare) is None and tubebe.rate_limit(bare) is None


def test_patch_is_not_retried() -> None:
    fake = Fake(lambda r: problem(503, "unavailable"))
    with pytest.raises(tubebe.ApiError) as info:
        update_location.sync("loc_1", client=fake.client(), body=LocationUpdate(name="x"), if_match='"3"')
    assert info.value.status == 503 and len(fake.calls) == 1
    assert fake.calls[0].headers["If-Match"] == '"3"'


def test_get_retried_on_connection_failure_patch_raises_network_error() -> None:
    state = {"n": 0}

    def flaky(r: httpx.Request) -> httpx.Response:
        state["n"] += 1
        if state["n"] == 1:
            raise httpx.ConnectError("refused", request=r)
        return httpx.Response(200, json=ORG)

    assert get_own_organization.sync(client=Fake(flaky).client()) is not None

    def down(r: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("refused", request=r)

    fake = Fake(down)
    with pytest.raises(tubebe.NetworkError):
        update_location.sync("loc_1", client=fake.client(), body=LocationUpdate(name="x"))
    assert len(fake.calls) == 1


def test_429_waits_retry_after() -> None:
    slept: list[float] = []
    answers = iter([problem(429, "rate_limited", {"Retry-After": "2"}), httpx.Response(200, json=ORG)])
    t = tubebe.TubebeTransport(
        token_source=tubebe.StaticToken("t"),
        transport=httpx.MockTransport(lambda r: next(answers)),
        sleep=slept.append,
    )
    with httpx.Client(transport=t, base_url=BASE) as c:
        assert c.get("/organizations/me").status_code == 200
    assert slept == [2.0]


def test_retry_after_beyond_limit_raises_with_retry_after() -> None:
    fake = Fake(lambda r: problem(429, "rate_limited", {"Retry-After": "120"}))
    with pytest.raises(tubebe.ApiError) as info:
        list_orders.sync(client=fake.client())
    assert info.value.code == "rate_limited" and info.value.retry_after == 120
    assert len(fake.calls) == 1


def test_503_not_configured_is_permanent_never_retried() -> None:
    fake = Fake(lambda r: problem(503, "not_configured", detail="Webhooks are not configured in this environment yet."))
    with pytest.raises(tubebe.ApiError) as info:
        list_orders.sync(client=fake.client())
    assert info.value.code == "not_configured" and info.value.status == 503
    assert len(fake.calls) == 1
    # A keyed POST, even with a Retry-After: still one attempt.
    fake = Fake(lambda r: problem(503, "not_configured", {"Retry-After": "1"}))
    with pytest.raises(tubebe.ApiError):
        create_location.sync(client=fake.client(), body=LocationCreate(name="Shop", kind="store"))
    assert len(fake.calls) == 1
    fake = Fake(lambda r: problem(503, "serial_space_exhausted"))
    with pytest.raises(tubebe.ApiError):
        list_orders.sync(client=fake.client())
    assert len(fake.calls) == 1


def test_transient_503_retried_with_backoff_and_retry_after() -> None:
    slept: list[float] = []
    answers = iter(
        [
            problem(503, "identity_provider_unavailable", {"Retry-After": "3"}),
            problem(503, "identity_provider_unavailable"),
            httpx.Response(200, json=ORG),
        ]
    )
    t = tubebe.TubebeTransport(
        token_source=tubebe.StaticToken("t"),
        transport=httpx.MockTransport(lambda r: next(answers)),
        sleep=slept.append,
    )
    with httpx.Client(transport=t, base_url=BASE) as c:
        assert c.get("/organizations/me").status_code == 200
    assert slept[0] == 3.0 and 0.5 <= slept[1] <= 1.0  # Retry-After, then the backoff step of attempt 1


def test_409_request_in_progress_retried_with_the_same_key_other_conflicts_not() -> None:
    answers = iter([problem(409, "request_in_progress"), httpx.Response(201, json=LOCATION, headers={"Idempotent-Replayed": "true"})])
    fake = Fake(lambda r: next(answers))
    created = create_location.sync(client=fake.client(), body=LocationCreate(name="Shop", kind="store"))
    assert created is not None and len(fake.calls) == 2
    assert fake.calls[0].headers["Idempotency-Key"] == fake.calls[1].headers["Idempotency-Key"]
    fake = Fake(lambda r: problem(409, "idempotency_key_reused"))
    with pytest.raises(tubebe.ApiError) as info:
        create_location.sync(client=fake.client(), body=LocationCreate(name="Shop", kind="store"))
    assert info.value.code == "idempotency_key_reused" and len(fake.calls) == 1


def test_async_not_configured_not_retried() -> None:
    fake = Fake(lambda r: problem(503, "not_configured"))

    async def run() -> None:
        async with fake.client() as tb:
            with pytest.raises(tubebe.ApiError) as info:
                await list_orders.asyncio(client=tb)
            assert info.value.code == "not_configured"

    asyncio.run(run())
    assert len(fake.calls) == 1


def test_non_problem_5xx_is_transient() -> None:
    answers = iter([httpx.Response(504, text="upstream timeout"), httpx.Response(200, json=ORG)])
    fake = Fake(lambda r: next(answers))
    assert get_own_organization.sync(client=fake.client()) is not None
    assert len(fake.calls) == 2


def test_is_transient() -> None:
    assert not is_transient(503, "not_configured")
    assert not is_transient(500, "serial_space_exhausted")
    assert is_transient(503, "identity_provider_unavailable")
    assert is_transient(503)
    assert is_transient(429, "rate_limited")
    assert is_transient(409, "request_in_progress")
    assert not is_transient(409, "idempotency_key_reused")
    assert not is_transient(422, "validation_failed")
    assert "not_configured" in PERMANENT_PROBLEMS


def test_retries_stop_after_max_retries() -> None:
    fake = Fake(lambda r: problem(500, "internal"))
    with pytest.raises(tubebe.ApiError):
        list_orders.sync(client=fake.client(max_retries=2))
    assert len(fake.calls) == 3


def test_problem_json_becomes_typed_api_error() -> None:
    fake = Fake(
        lambda r: problem(
            422,
            "validation_failed",
            detail="1 field",
            request_id="req-1",
            errors=[{"field": "lines[0].quantity.value", "code": "must_be_positive"}],
        )
    )
    with pytest.raises(tubebe.ApiError) as info:
        create_location.sync(client=fake.client(), body=LocationCreate(name="", kind="store"))
    e = info.value
    assert (e.status, e.code, e.request_id, e.detail) == (422, "validation_failed", "req-1", "1 field")
    assert [(x.field, x.code) for x in e.errors] == [("lines[0].quantity.value", "must_be_positive")]
    assert e.problem is not None and e.problem.code == "validation_failed"
    assert str(e) == "422 validation_failed: 1 field"


def test_problem_extension_members() -> None:
    fake = Fake(
        lambda r: problem(
            409,
            "invalid_state",
            doc_url="https://developers.tubebe.africa/errors/invalid_state",
            suggested_action="Fetch the order and check its status.",
            error_source="source_system",
            connection_id="con_1",
            source_code="ODOO-E42",
        )
    )
    with pytest.raises(tubebe.ApiError) as info:
        list_orders.sync(client=fake.client(max_retries=0))
    e = info.value
    assert e.doc_url == "https://developers.tubebe.africa/errors/invalid_state"
    assert (e.suggested_action, e.error_source) == ("Fetch the order and check its status.", "source_system")
    assert (e.connection_id, e.source_code) == ("con_1", "ODOO-E42")


def test_non_problem_error_body() -> None:
    fake = Fake(lambda r: httpx.Response(504, text="upstream timeout", headers={"X-Request-Id": "abc"}))
    with pytest.raises(tubebe.ApiError) as info:
        list_orders.sync(client=fake.client(max_retries=0))
    assert info.value.code == "http_504" and info.value.request_id == "abc" and info.value.body == "upstream timeout"


def _order(i: int) -> dict[str, Any]:
    return {
        "id": f"ord_{i}",
        "object": "order",
        "status": "accepted",
        "buyer_id": "org_b",
        "supplier_id": "org_s",
        "currency": "KES",
        "lines": [],
        "created_at": "2026-10-01T08:30:00Z",
        "updated_at": "2026-10-01T08:30:00Z",
    }


PAGES = {
    None: {"data": [_order(1), _order(2)], "has_more": True, "next_cursor": "c1"},
    "c1": {"data": [_order(3)], "has_more": True, "next_cursor": "c2"},
    "c2": {"data": [], "has_more": False, "next_cursor": None},
}


def _pager(r: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json=PAGES[r.url.params.get("cursor")])


def test_paginate_follows_cursors_and_keeps_filters() -> None:
    fake = Fake(_pager)
    ids = [o.id for o in tubebe.paginate(list_orders.sync, client=fake.client(), status="accepted", limit=2)]
    assert ids == ["ord_1", "ord_2", "ord_3"]
    assert len(fake.calls) == 3
    assert all(c.url.params["status"] == "accepted" and c.url.params["limit"] == "2" for c in fake.calls)


def test_apaginate() -> None:
    fake = Fake(_pager)

    async def run() -> list[str]:
        async with fake.client() as tb:
            return [o.id async for o in tubebe.apaginate(list_orders.asyncio, client=tb)]

    assert asyncio.run(run()) == ["ord_1", "ord_2", "ord_3"]
    assert fake.tokens == 1


def test_async_post_retry_keeps_key() -> None:
    answers = iter([problem(503, "unavailable"), httpx.Response(201, json=LOCATION)])
    fake = Fake(lambda r: next(answers))

    async def run() -> Any:
        async with fake.client() as tb:
            return await create_location.asyncio(client=tb, body=LocationCreate(name="Shop", kind="store"))

    assert asyncio.run(run()) is not None
    assert len({c.headers["Idempotency-Key"] for c in fake.calls}) == 1 and len(fake.calls) == 2


def test_default_headers_and_override() -> None:
    fake = Fake(lambda r: httpx.Response(200, json=ORG))
    tb = fake.client(version="2026-10-01")
    get_own_organization.sync(client=tb)
    get_own_organization.sync(client=tb, tubebe_version="2026-11-01")
    assert fake.calls[0].headers["Tubebe-Version"] == "2026-10-01"
    assert "Tubebe-Organization" not in fake.calls[0].headers  # withdrawn: the organisation comes from the credential
    assert fake.calls[1].headers["Tubebe-Version"] == "2026-11-01"


def test_unknown_enum_values_are_tolerated() -> None:
    order = Order.from_dict({**_order(1), "status": "partially_invoiced_in_2027"})
    status: str = order.status  # typed as the known values; the unknown one is kept as it is
    assert status == "partially_invoiced_in_2027"


def test_environments_and_from_env() -> None:
    assert tubebe.connect(client_id="c", client_secret="s")._base_url == "https://sandbox.tubebe.africa/v1"
    prod = tubebe.from_env({"TUBEBE_CLIENT_ID": "c", "TUBEBE_CLIENT_SECRET": "s", "TUBEBE_ENVIRONMENT": "production"})
    assert prod._base_url == "https://api.tubebe.africa/v1"
    with pytest.raises(tubebe.TubebeError):
        tubebe.connect()


def test_access_token_instead_of_client_credentials() -> None:
    fake = Fake(lambda r: httpx.Response(200, json=ORG))
    mock = httpx.MockTransport(fake)
    tb = tubebe.connect(access_token=lambda: "user-token", base_url=BASE, transport=mock)
    get_own_organization.sync(client=tb)
    assert fake.calls[0].headers["Authorization"] == "Bearer user-token" and fake.tokens == 0


def test_upload_file_sends_the_given_content_type() -> None:
    stored = {
        "id": "fil_1",
        "object": "file",
        "purpose": "delivery_photo",
        "content_type": "image/jpeg",
        "size_bytes": 4,
        "sha256": "a" * 64,
        "retain_until": "2026-10-08T00:00:00Z",
        "created_at": "2026-10-01T00:00:00Z",
    }
    fake = Fake(lambda r: httpx.Response(201, json=stored))
    f = tubebe.upload_file(client=fake.client(), content=b"\xff\xd8\xff\xe0", content_type="image/jpeg", purpose="delivery_photo")
    assert f.id == "fil_1"
    call = fake.calls[0]
    assert call.headers["Content-Type"] == "image/jpeg" and call.content == b"\xff\xd8\xff\xe0"
    assert call.url.params["purpose"] == "delivery_photo" and call.headers["Idempotency-Key"]


def test_parse_retry_after() -> None:
    assert parse_retry_after("3") == 3.0
    assert parse_retry_after(None) is None
    assert parse_retry_after("Thu, 01 Jan 2026 00:00:10 GMT", now=1767225600.0) == 10.0
    assert parse_retry_after("soon") is None


def test_paginate_stops_on_a_cursor_that_does_not_advance() -> None:
    stuck = {"data": [_order(1)], "has_more": True, "next_cursor": "same"}
    fake = Fake(lambda r: httpx.Response(200, json=stuck))
    with pytest.raises(tubebe.TubebeError, match="did not advance"):
        list(tubebe.paginate(list_orders.sync, client=fake.client()))
    assert len(fake.calls) == 2
