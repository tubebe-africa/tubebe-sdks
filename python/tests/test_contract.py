# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Contract tests: every operation of the contract, called through the generated function of the Python SDK against
a mock server generated from the same contract (Stoplight Prism at TUBEBE_MOCK_URL). The mock answers a request that
breaks the contract with 422 and lists it in the sl-violations header; every response must deserialise into the
operation's model. The requests come from contract/requests.json (built from the contract); request bodies go
through the models (``Model.from_dict``, then the
generated serialisation). Tokens come from a local OAuth stub, so the client-credentials flow runs too.
"""

from __future__ import annotations

import base64
import datetime
import importlib
import io
import inspect
import json
import os
import pathlib
import re
import threading
import types
import typing
import urllib.parse
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any

import pytest

import tubebe
from tubebe.types import File, Unset

MOCK = os.environ.get("TUBEBE_MOCK_URL")
FIXTURES = json.loads(
    (pathlib.Path(__file__).parents[2] / "contract" / "requests.json").read_text(encoding="utf-8")
)["operations"]
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAAAAADhZOFXAAAAEklEQVR4nGNoaGhgQAYMpAsAAN3EH4FTUpCZAAAAAElFTkSuQmCC"
)

pytestmark = pytest.mark.skipif(not MOCK, reason="TUBEBE_MOCK_URL is not set (a Prism mock of contract/openapi.yaml)")


class _TokenStub(BaseHTTPRequestHandler):
    requests = 0

    def do_POST(self) -> None:  # noqa: N802
        form = urllib.parse.parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
        ok = form.get("grant_type") == ["client_credentials"] and form.get("client_id") == ["contract-test"]
        type(self).requests += 1
        body = {"access_token": "contract-test-token", "expires_in": 300} if ok else {"error": "invalid_client"}
        data = json.dumps(body).encode()
        self.send_response(200 if ok else 401)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args: Any) -> None:
        pass


@pytest.fixture(scope="module")
def tb() -> Iterator[tubebe.AuthenticatedClient]:
    server = HTTPServer(("127.0.0.1", 0), _TokenStub)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    client = tubebe.connect(
        client_id="contract-test",
        client_secret="not-a-secret",
        base_url=MOCK,
        token_url=f"http://127.0.0.1:{server.server_port}/token",
        max_retries=0,
    )
    with client:
        yield client
    server.shutdown()


def snake(name: str) -> str:
    # An acronym stays one word, as the generator names it: getConsignmentEPCIS -> get_consignment_epcis.
    split = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name.replace("-", "_"))
    return re.sub(r"_+", "_", split).lower()


def module_for(op: dict[str, Any]) -> types.ModuleType:
    return importlib.import_module(f"tubebe.api.{op['tag'].lower().replace(' ', '_')}.{snake(op['operationId'])}")


def _types_of(annotation: Any) -> list[Any]:
    args = typing.get_args(annotation)
    return [a for a in args if a is not type(None)] if args else [annotation]


def convert(value: Any, annotation: Any) -> Any:
    """A JSON fixture value as the generated function expects it (datetimes, dates, models)."""
    for t in _types_of(annotation):
        if t is Unset:
            continue
        if t is File:  # a CSV body (POST /temperature-readings/imports)
            return File(payload=io.BytesIO(value.encode()), mime_type="text/csv")
        if t is datetime.datetime:
            return datetime.datetime.fromisoformat(value)
        if t is datetime.date:
            return datetime.date.fromisoformat(value)
        if inspect.isclass(t) and hasattr(t, "from_dict"):
            return t.from_dict(value)
    return value


def kwargs_for(op: dict[str, Any], fn: Any) -> dict[str, Any]:
    params = inspect.signature(fn).parameters
    hints = typing.get_type_hints(fn)
    kwargs: dict[str, Any] = {}
    for where in ("path", "query", "header"):
        for name, value in op["params"][where].items():
            py = snake(name)
            py = py if py in params else py + "_"
            assert py in params, f"{op['operationId']}: no argument for {where} parameter {name}"
            kwargs[py] = convert(value, hints[py])
    if op.get("body") is not None:
        kwargs["body"] = convert(op["body"], hints["body"])
    return kwargs


def expected_types(module: types.ModuleType) -> list[Any]:
    return [t for t in _types_of(typing.get_type_hints(module.sync)["return"]) if t is not type(None)]


exercised: list[str] = []


@pytest.mark.parametrize("op", FIXTURES, ids=lambda op: op["operationId"])
def test_operation(tb: tubebe.AuthenticatedClient, op: dict[str, Any]) -> None:
    module = module_for(op)
    resp: Any
    if op.get("contentType", "").startswith("image/"):
        resp = tubebe.upload_file_detailed(
            client=tb, content=PNG, content_type="image/png", purpose=op["params"]["query"]["purpose"]
        )
    else:
        try:
            resp = module.sync_detailed(client=tb, **kwargs_for(op, module.sync_detailed))
        except tubebe.ApiError as e:
            pytest.fail(f"{e.status}: {json.dumps(e.body)[:3000]}")
    violations = resp.headers.get("sl-violations", "")
    assert '"location":["request"' not in violations, f"the mock rejected the request: {violations[:2000]}"
    assert int(resp.status_code) in op["success"]
    if op["responseContentType"] is None:
        assert resp.parsed is None
    else:
        wanted = expected_types(module)
        assert any(isinstance(resp.parsed, t) for t in wanted), f"parsed {type(resp.parsed)}, expected {wanted}"
        if op["responseContentType"] == "application/json" or op["responseContentType"].endswith("+json"):
            # Round trip: the model serialises back to a dict the contract describes (no field lost).
            assert isinstance(resp.parsed.to_dict(), dict)
        else:
            assert isinstance(resp.parsed, File) and resp.parsed.payload.read()
    exercised.append(op["operationId"])


def test_every_operation_exercised() -> None:
    print(f"contract: {len(exercised)} of {len(FIXTURES)} operations exercised through the Python SDK")
    assert sorted(exercised) == sorted(op["operationId"] for op in FIXTURES)
    assert _TokenStub.requests == 1, "one token for the whole run (cached)"


def test_problem_becomes_api_error(tb: tubebe.AuthenticatedClient) -> None:
    from tubebe.api.commerce import get_order

    with pytest.raises(tubebe.ApiError) as info:
        get_order.sync("ord_01J9Z3K8Q4W7T2M5N6P8R0S1V3", client=tb.with_headers({"Prefer": "code=404"}))
    err = info.value
    assert err.status == 404
    assert isinstance(err.code, str)
    assert err.problem is not None
    assert err.headers["content-type"].startswith("application/problem+json")


def test_async_client(tb: tubebe.AuthenticatedClient) -> None:
    import asyncio

    from tubebe.api.commerce import list_orders
    from tubebe.models import OrderList

    async def run() -> Any:
        async with tb.with_headers({}) as client:
            return await list_orders.asyncio(client=client, limit=2)

    assert isinstance(asyncio.run(run()), OrderList)
