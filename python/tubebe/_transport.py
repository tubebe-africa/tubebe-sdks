# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The httpx transport under every SDK call: tokens, Idempotency-Key, retries, problem errors (sync and async)."""

from __future__ import annotations

import asyncio
import email.utils
import random
import threading
import time
import uuid
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

import httpx

from .exceptions import ApiError, AuthenticationError, NetworkError

RETRYABLE_STATUS = frozenset({408, 425, 429, 500, 502, 503, 504})
"""Statuses that may pass by themselves: timeouts, rate limits and server errors (unless the problem says otherwise)."""
IDEMPOTENT_METHODS = frozenset({"GET", "HEAD", "OPTIONS", "PUT", "DELETE"})
PERMANENT_PROBLEMS = frozenset({"not_configured", "serial_space_exhausted"})
"""Problem codes no retry can fix, whatever their status: raised at once. ``not_configured`` (503): the feature is
switched off in this environment and stays off until it is configured; ``serial_space_exhausted`` (503): the request
itself must change."""
TRANSIENT_PROBLEMS = frozenset({"request_in_progress"})
"""Problem codes that pass by themselves although their status is not 5xx: ``request_in_progress`` (409), the first
request with the same Idempotency-Key is still running; repeating it gets that request's answer."""


def is_transient(status: int, code: str | None = None) -> bool:
    """Whether a failed answer is transient, so that repeating the same request may succeed: a 408, 425, 429 or 5xx
    whose problem code is not permanent, or a problem code that is transient by nature (``request_in_progress``)."""
    if code is not None and code in PERMANENT_PROBLEMS:
        return False
    if code is not None and code in TRANSIENT_PROBLEMS:
        return True
    return status in RETRYABLE_STATUS


def _may_be_transient(status: int) -> bool:
    return status in RETRYABLE_STATUS or status == 409


def problem_code(response: httpx.Response) -> str | None:
    """The ``code`` of an RFC 9457 problem answer (its body already read); None otherwise."""
    if "json" not in response.headers.get("Content-Type", ""):
        return None
    try:
        body: Any = response.json()
    except ValueError:
        return None
    code = body.get("code") if isinstance(body, dict) else None
    return code if isinstance(code, str) else None


@dataclass(frozen=True)
class RetryPolicy:
    """When and how long to wait before repeating a request."""

    max_retries: int = 3
    """Retries after the first attempt. 0 disables retries."""
    base_delay: float = 0.5
    """First backoff step in seconds; doubles per attempt, with jitter."""
    max_delay: float = 8.0
    """Ceiling of one backoff step."""
    max_retry_after: float = 60.0
    """A ``Retry-After`` longer than this is not waited for: the 429 or 503 is raised as ApiError."""

    def backoff(self, attempt: int, rand: Callable[[], float] = random.random) -> float:
        step = min(self.max_delay, self.base_delay * 2**attempt)
        return float(step * (0.5 + rand() / 2))


def is_retryable_request(request: httpx.Request) -> bool:
    """Retry only what cannot be applied twice: idempotent methods, and POSTs with an Idempotency-Key. Never PATCH."""
    m = request.method.upper()
    return m in IDEMPOTENT_METHODS or (m == "POST" and "Idempotency-Key" in request.headers)


def parse_retry_after(value: str | None, now: float | None = None) -> float | None:
    """``Retry-After`` in seconds (delay-seconds or an HTTP date); None when absent or unreadable."""
    if not value or not value.strip():
        return None
    v = value.strip()
    if v.isdigit():
        return float(v)
    try:
        at = email.utils.parsedate_to_datetime(v)
    except (TypeError, ValueError):
        return None
    return max(0.0, at.timestamp() - (time.time() if now is None else now))


class ClientCredentials:
    """OAuth 2.0 client credentials against Tubebe ID; the token is cached and refreshed before it expires."""

    def __init__(
        self,
        *,
        client_id: str,
        client_secret: str,
        token_url: str,
        scope: str | None = None,
        retry: RetryPolicy | None = None,
        user_agent: str | None = None,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.token_url = token_url
        self._form = {"grant_type": "client_credentials", "client_id": client_id, "client_secret": client_secret}
        if scope:
            self._form["scope"] = scope
        self._retry = retry or RetryPolicy()
        self._headers = {"Accept": "application/json", **({"User-Agent": user_agent} if user_agent else {})}
        self._clock = clock
        self._token: str | None = None
        self._refresh_at = 0.0
        self._lock = threading.Lock()
        self._alock: asyncio.Lock | None = None

    def invalidate(self, token: str) -> None:
        if self._token == token:
            self._token = None
            self._refresh_at = 0.0

    def _current(self) -> str | None:
        return self._token if self._token is not None and self._clock() < self._refresh_at else None

    def token(self, transport: httpx.BaseTransport, sleep: Callable[[float], None]) -> str:
        with self._lock:
            current = self._current()
            if current is not None:
                return current
            for attempt in range(self._retry.max_retries + 1):
                request = httpx.Request("POST", self.token_url, data=self._form, headers=self._headers)
                try:
                    response = transport.handle_request(request)
                    response.read()
                except httpx.TransportError as e:
                    if attempt < self._retry.max_retries:
                        sleep(self._retry.backoff(attempt))
                        continue
                    raise NetworkError(f"token request to {self.token_url} failed: {e}") from e
                wait = self._wait(response, attempt)
                if wait is not None:
                    sleep(wait)
                    continue
                return self._accept(response)
            raise AssertionError("unreachable")

    async def atoken(self, transport: httpx.AsyncBaseTransport, sleep: Callable[[float], Awaitable[None]]) -> str:
        if self._alock is None:
            self._alock = asyncio.Lock()
        async with self._alock:
            current = self._current()
            if current is not None:
                return current
            for attempt in range(self._retry.max_retries + 1):
                request = httpx.Request("POST", self.token_url, data=self._form, headers=self._headers)
                try:
                    response = await transport.handle_async_request(request)
                    await response.aread()
                except httpx.TransportError as e:
                    if attempt < self._retry.max_retries:
                        await sleep(self._retry.backoff(attempt))
                        continue
                    raise NetworkError(f"token request to {self.token_url} failed: {e}") from e
                wait = self._wait(response, attempt)
                if wait is not None:
                    await sleep(wait)
                    continue
                return self._accept(response)
            raise AssertionError("unreachable")

    def _wait(self, response: httpx.Response, attempt: int) -> float | None:
        if response.status_code in RETRYABLE_STATUS and attempt < self._retry.max_retries:
            after = parse_retry_after(response.headers.get("Retry-After"))
            if after is None:
                return self._retry.backoff(attempt)
            if after <= self._retry.max_retry_after:
                return after
        return None

    def _accept(self, response: httpx.Response) -> str:
        try:
            body: Any = response.json()
        except ValueError:
            body = {}
        if not isinstance(body, dict):
            body = {}
        token = body.get("access_token")
        if response.status_code != 200 or not isinstance(token, str):
            error, description = body.get("error"), body.get("error_description")
            raise AuthenticationError(
                f"Tubebe ID refused the client credentials ({response.status_code}"
                f"{' ' + error if error else ''}{': ' + description if description else ''})",
                status=response.status_code,
                error=error,
                error_description=description,
            )
        expires_in = body.get("expires_in")
        lifetime = float(expires_in) if isinstance(expires_in, (int, float)) else 300.0
        # Refresh before expiry: 30 s early, or a tenth of the lifetime for short-lived tokens.
        self._refresh_at = self._clock() + lifetime - min(30.0, lifetime / 10)
        self._token = token
        return token


class StaticToken:
    """A bearer token the caller manages (a fixed string, or a function returning the current one)."""

    def __init__(self, token: str | Callable[[], str]) -> None:
        self._get = token if callable(token) else (lambda: token)

    def invalidate(self, token: str) -> None:
        pass


TokenSource = ClientCredentials | StaticToken


class TubebeTransport(httpx.BaseTransport, httpx.AsyncBaseTransport):
    """Adds the bearer token (one retry with a fresh token on 401), an Idempotency-Key on every POST without one
    (the same on every retry), and retries of transient failures only (is_transient: 408, 425, 429 and 5xx, and 409
    request_in_progress; never a permanent problem such as 503 not_configured), with exponential backoff and jitter or
    the answer's Retry-After, and on connection failures, for retryable requests only. Any 4xx or 5xx that is final
    raises ApiError."""

    def __init__(
        self,
        *,
        token_source: TokenSource | None,
        retry: RetryPolicy | None = None,
        transport: httpx.BaseTransport | None = None,
        async_transport: httpx.AsyncBaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        async_sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
    ) -> None:
        self._tokens = token_source
        self._retry = retry or RetryPolicy()
        self._sync = transport
        self._async = async_transport
        self._sleep = sleep
        self._async_sleep = async_sleep

    # -- sync

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        if self._sync is None:
            self._sync = httpx.HTTPTransport()
        inner = self._sync
        _prepare(request)
        request.read()  # buffered, so every attempt sends the same bytes
        retryable = is_retryable_request(request)
        refreshed = False
        attempt = 0
        while True:
            token = self._token_sync(inner)
            if token is not None:
                request.headers["Authorization"] = f"Bearer {token}"
            try:
                response = inner.handle_request(request)
            except httpx.TransportError as e:
                if retryable and attempt < self._retry.max_retries:
                    self._sleep(self._retry.backoff(attempt))
                    attempt += 1
                    continue
                raise NetworkError(f"{request.method} {request.url}: {e}") from e
            if response.status_code == 401 and token is not None and not refreshed:
                refreshed = True
                assert self._tokens is not None
                self._tokens.invalidate(token)
                response.close()
                continue
            if retryable and attempt < self._retry.max_retries and _may_be_transient(response.status_code):
                response.read()  # the problem code decides whether it is transient
            wait = self._wait(response, retryable, attempt)
            if wait is not None:
                response.close()
                self._sleep(wait)
                attempt += 1
                continue
            if response.status_code >= 400:
                try:
                    response.read()
                finally:
                    response.close()
                raise ApiError.from_response(response)
            return response

    def _token_sync(self, inner: httpx.BaseTransport) -> str | None:
        if self._tokens is None:
            return None
        if isinstance(self._tokens, StaticToken):
            return self._tokens._get()
        return self._tokens.token(inner, self._sleep)

    # -- async

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if self._async is None:
            self._async = httpx.AsyncHTTPTransport()
        inner = self._async
        _prepare(request)
        await request.aread()
        retryable = is_retryable_request(request)
        refreshed = False
        attempt = 0
        while True:
            token: str | None = None
            if isinstance(self._tokens, StaticToken):
                token = self._tokens._get()
            elif self._tokens is not None:
                token = await self._tokens.atoken(inner, self._async_sleep)
            if token is not None:
                request.headers["Authorization"] = f"Bearer {token}"
            try:
                response = await inner.handle_async_request(request)
            except httpx.TransportError as e:
                if retryable and attempt < self._retry.max_retries:
                    await self._async_sleep(self._retry.backoff(attempt))
                    attempt += 1
                    continue
                raise NetworkError(f"{request.method} {request.url}: {e}") from e
            if response.status_code == 401 and token is not None and not refreshed:
                refreshed = True
                assert self._tokens is not None
                self._tokens.invalidate(token)
                await response.aclose()
                continue
            if retryable and attempt < self._retry.max_retries and _may_be_transient(response.status_code):
                await response.aread()  # the problem code decides whether it is transient
            wait = self._wait(response, retryable, attempt)
            if wait is not None:
                await response.aclose()
                await self._async_sleep(wait)
                attempt += 1
                continue
            if response.status_code >= 400:
                try:
                    await response.aread()
                finally:
                    await response.aclose()
                raise ApiError.from_response(response)
            return response

    # -- shared

    def _wait(self, response: httpx.Response, retryable: bool, attempt: int) -> float | None:
        """Seconds to wait before the next attempt, or None to stop here: only a transient failure (is_transient) of a
        retryable request is repeated, never a permanent problem such as 503 not_configured."""
        if not retryable or attempt >= self._retry.max_retries or not _may_be_transient(response.status_code):
            return None
        if not is_transient(response.status_code, problem_code(response)):
            return None
        after = parse_retry_after(response.headers.get("Retry-After"))
        if after is None:
            return self._retry.backoff(attempt)
        return after if after <= self._retry.max_retry_after else None

    def close(self) -> None:
        if self._sync is not None:
            self._sync.close()

    async def aclose(self) -> None:
        if self._async is not None:
            await self._async.aclose()


def _prepare(request: httpx.Request) -> None:
    if request.method.upper() == "POST" and "Idempotency-Key" not in request.headers:
        request.headers["Idempotency-Key"] = str(uuid.uuid4())
