# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Building a configured client."""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from typing import Literal

import httpx

from ._transport import ClientCredentials, RetryPolicy, StaticToken, TokenSource, TubebeTransport
from .client import AuthenticatedClient
from .exceptions import TubebeError

__version__ = "0.2.0"

Environment = Literal["sandbox", "production"]

ENVIRONMENTS: dict[str, dict[str, str]] = {
    "sandbox": {
        "base_url": "https://sandbox.tubebe.africa/v1",
        "token_url": "https://sandbox-auth.tubebe.africa/realms/tubebe-keys/protocol/openid-connect/token",
    },
    "production": {
        "base_url": "https://api.tubebe.africa/v1",
        "token_url": "https://auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token",
    },
}
"""API base URL and Tubebe ID token endpoint of each environment. Credentials are never valid across them.

The sandbox default is the ``tubebe-keys`` realm, which issues the keys made in the developer console
(developers.tubebe.africa/console). A sandbox key Tubebe issued by invitation uses realm ``tubebe``: pass
``token_url="https://sandbox-auth.tubebe.africa/realms/tubebe/protocol/openid-connect/token"`` (or set
``TUBEBE_TOKEN_URL``)."""


def connect(
    *,
    client_id: str | None = None,
    client_secret: str | None = None,
    environment: Environment = "sandbox",
    scope: str | None = None,
    access_token: str | Callable[[], str] | None = None,
    base_url: str | None = None,
    token_url: str | None = None,
    version: str | None = None,
    max_retries: int | None = None,
    retry: RetryPolicy | None = None,
    timeout: float = 30.0,
    user_agent: str | None = None,
    transport: httpx.BaseTransport | None = None,
    async_transport: httpx.AsyncBaseTransport | None = None,
) -> AuthenticatedClient:
    """A client for the Tubebe API, to pass as ``client=`` to every operation in ``tubebe.api``.

    Authenticates with OAuth 2.0 client credentials (``client_id``, ``client_secret``) against the environment's
    Tubebe ID, or with a bearer token you manage (``access_token``). ``version`` sets ``Tubebe-Version`` on
    every call; the organisation always comes from the credential. Every POST gets an Idempotency-Key unless you
    pass one; retryable calls are retried on 429 and 5xx (``max_retries``, default 3). Any 4xx or 5xx raises
    ``tubebe.ApiError``. ``transport``/``async_transport`` replace the underlying httpx transports (tests, proxies).
    """
    if environment not in ENVIRONMENTS:
        raise TubebeError(f"unknown environment {environment!r}: sandbox or production")
    env = ENVIRONMENTS[environment]
    policy = retry or RetryPolicy()
    if max_retries is not None:
        policy = RetryPolicy(max_retries, policy.base_delay, policy.max_delay, policy.max_retry_after)
    agent = f"tubebe-sdk-python/{__version__}" + (f" {user_agent}" if user_agent else "")

    tokens: TokenSource
    if access_token is not None:
        tokens = StaticToken(access_token)
    elif client_id and client_secret:
        tokens = ClientCredentials(
            client_id=client_id,
            client_secret=client_secret,
            token_url=token_url or env["token_url"],
            scope=scope,
            retry=policy,
            user_agent=agent,
        )
    else:
        raise TubebeError("tubebe.connect needs client_id and client_secret (or access_token)")

    headers = {"User-Agent": agent}
    if version:
        headers["Tubebe-Version"] = version
    tubebe_transport = TubebeTransport(
        token_source=tokens, retry=policy, transport=transport, async_transport=async_transport
    )
    return AuthenticatedClient(
        base_url=base_url or env["base_url"],
        # The transport sets the Authorization header on every attempt; this placeholder is always replaced.
        token="managed-by-the-sdk",
        headers=headers,
        timeout=httpx.Timeout(timeout),
        raise_on_unexpected_status=True,
        httpx_args={"transport": tubebe_transport},
    )


def from_env(env: Mapping[str, str] | None = None, **overrides: object) -> AuthenticatedClient:
    """``connect()`` configured from the environment: TUBEBE_CLIENT_ID, TUBEBE_CLIENT_SECRET, TUBEBE_ENVIRONMENT
    (sandbox or production; default sandbox), and optionally TUBEBE_BASE_URL, TUBEBE_TOKEN_URL, TUBEBE_VERSION.
    Keyword ``overrides`` win."""
    e = os.environ if env is None else env

    def pick(name: str) -> str | None:
        return e.get(name) or None

    kwargs: dict[str, object] = {
        "client_id": pick("TUBEBE_CLIENT_ID"),
        "client_secret": pick("TUBEBE_CLIENT_SECRET"),
        "environment": pick("TUBEBE_ENVIRONMENT") or "sandbox",
        "base_url": pick("TUBEBE_BASE_URL"),
        "token_url": pick("TUBEBE_TOKEN_URL"),
        "version": pick("TUBEBE_VERSION"),
    }
    kwargs.update(overrides)
    return connect(**kwargs)  # type: ignore[arg-type]
