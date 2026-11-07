# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The errors the SDK raises. Every one is a TubebeError."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

import httpx

from .models.problem import Problem
from .models.problem_errors_item import ProblemErrorsItem


class TubebeError(Exception):
    """Base class of every error the SDK raises."""


class ApiError(TubebeError):
    """The API answered with a 4xx or 5xx status (RFC 9457 problem details).

    Branch on ``code`` (stable), never on ``title`` or ``detail``. ``request_id`` is what support needs.
    """

    status: int
    code: str
    """Stable machine-readable code, for example ``validation_failed``; ``http_<status>`` when the body was not a problem."""
    title: str | None
    detail: str | None
    type: str | None
    instance: str | None
    request_id: str | None
    doc_url: str | None
    """The code's page in the error dictionary (``GET /errors`` lists every code)."""
    suggested_action: str | None
    """What to do next, in plain words. Show it to people; never branch on it."""
    error_source: str | None
    """Who must act: ``tubebe``, ``connection`` (an integration connection) or ``source_system`` (the system behind it)."""
    connection_id: str | None
    source_code: str | None
    """The source system's own error code, verbatim, when ``error_source`` is ``source_system``."""
    errors: list[ProblemErrorsItem]
    """Field errors of a 422 ``validation_failed``; empty otherwise."""
    problem: Problem | None
    """The parsed problem document, when the body was one."""
    body: Any
    """The response body: parsed JSON when it was JSON, else text."""
    retry_after: float | None
    """Seconds to wait before retrying (429, some 503), from ``Retry-After``."""
    headers: Mapping[str, str]

    def __init__(self, status: int, body: Any, headers: Mapping[str, str]) -> None:
        problem: Problem | None = None
        if isinstance(body, dict) and isinstance(body.get("code"), str):
            try:
                problem = Problem.from_dict(body)
            except (KeyError, TypeError, ValueError):
                problem = None
        p = body if isinstance(body, dict) else {}
        self.status = status
        self.code = p["code"] if isinstance(p.get("code"), str) else f"http_{status}"
        self.title = _str(p.get("title"))
        self.detail = _str(p.get("detail"))
        self.type = _str(p.get("type"))
        self.instance = _str(p.get("instance"))
        self.request_id = _str(p.get("request_id")) or headers.get("x-request-id")
        self.doc_url = _str(p.get("doc_url"))
        self.suggested_action = _str(p.get("suggested_action"))
        self.error_source = _str(p.get("error_source"))
        self.connection_id = _str(p.get("connection_id"))
        self.source_code = _str(p.get("source_code"))
        self.errors = list(problem.errors) if problem is not None and isinstance(problem.errors, list) else []
        self.problem = problem
        self.body = body
        self.headers = headers
        ra = headers.get("retry-after", "")
        self.retry_after = float(ra) if ra.strip().isdigit() else None
        suffix = f": {self.detail}" if self.detail else f": {self.title}" if self.title else ""
        super().__init__(f"{status} {self.code}{suffix}")

    @classmethod
    def from_response(cls, response: httpx.Response) -> ApiError:
        """Build from a response whose body has been read."""
        text = response.text
        body: Any = text
        if text:
            try:
                body = json.loads(text)
            except ValueError:
                body = text
        return cls(response.status_code, body, response.headers)


class AuthenticationError(TubebeError):
    """Tubebe ID (the token endpoint) refused the client credentials."""

    def __init__(
        self, message: str, *, status: int | None = None, error: str | None = None, error_description: str | None = None
    ) -> None:
        super().__init__(message)
        self.status = status
        self.error = error
        """OAuth 2.0 error code, for example ``invalid_client``."""
        self.error_description = error_description


class NetworkError(TubebeError):
    """The request never got an HTTP response (DNS, TLS, connection reset, timeout), after any retries."""


def _str(v: object) -> str | None:
    return v if isinstance(v, str) else None
