# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Tubebe API SDK for Python, generated from the API's OpenAPI 3.1 contract.

    import tubebe
    from tubebe.api.network import get_own_organization

    tb = tubebe.connect(client_id="...", client_secret="...", environment="sandbox")
    org = get_own_organization.sync(client=tb)

Operations are in ``tubebe.api.<tag>`` (one module per operation, each with ``sync``, ``sync_detailed``,
``asyncio`` and ``asyncio_detailed``); models in ``tubebe.models``. Hand-written here: ``connect``/``from_env``
(tokens, Idempotency-Key, retries), ``paginate``, ``upload_file``, the errors, and ``verify_webhook`` and
``parse_event`` for webhook deliveries (typed events in ``tubebe.events``).
"""

from dataclasses import dataclass
from typing import Any

from ._connect import ENVIRONMENTS, Environment, __version__, connect, from_env
from ._transport import ClientCredentials, RetryPolicy, StaticToken, TubebeTransport
from .client import AuthenticatedClient, Client
from .exceptions import ApiError, AuthenticationError, NetworkError, TubebeError
from .files import aupload_file, upload_file, upload_file_detailed
from .pagination import apages, apaginate, pages, paginate
from .types import UNSET, File, Response, Unset
from . import events
from ._event_base import EventData, TubebeEvent, UnknownEvent
from .events import WebhookEvent
from .webhooks import WebhookVerificationError, parse_event, verify_webhook


def was_replayed(response: Response[Any]) -> bool:
    """True when the API replayed a stored response for a repeated Idempotency-Key instead of applying the write
    again (header ``Idempotent-Replayed: true``). Pass the result of a ``*_detailed`` call."""
    return response.headers.get("Idempotent-Replayed", "").lower() == "true"


def etag(response: Response[Any]) -> str | None:
    """The ``ETag`` of a ``*_detailed`` response, to send back as ``if_match`` on an update."""
    return response.headers.get("ETag")


@dataclass(frozen=True)
class RateLimit:
    """Where the caller stands with its rate limit (the ``RateLimit-*`` headers on every authenticated response)."""

    limit: int  # the burst: requests the client can make at once with a full bucket
    remaining: int  # requests left in the bucket now
    reset: int  # seconds until the bucket is full again
    policy: str | None  # "<burst>;w=1;burst=<burst>;rate=<requests per second>"


def rate_limit(response: Response[Any]) -> RateLimit | None:
    """The rate-limit headers of a ``*_detailed`` response, or None when it carries none."""
    h = response.headers
    try:
        return RateLimit(
            limit=int(h["RateLimit-Limit"]),
            remaining=int(h["RateLimit-Remaining"]),
            reset=int(h["RateLimit-Reset"]),
            policy=h.get("RateLimit-Policy"),
        )
    except (KeyError, ValueError):
        return None


__all__ = [
    "ENVIRONMENTS",
    "UNSET",
    "ApiError",
    "AuthenticatedClient",
    "AuthenticationError",
    "Client",
    "ClientCredentials",
    "Environment",
    "EventData",
    "File",
    "NetworkError",
    "RateLimit",
    "Response",
    "RetryPolicy",
    "StaticToken",
    "TubebeError",
    "TubebeEvent",
    "TubebeTransport",
    "UnknownEvent",
    "Unset",
    "WebhookEvent",
    "WebhookVerificationError",
    "__version__",
    "apages",
    "apaginate",
    "aupload_file",
    "connect",
    "etag",
    "events",
    "from_env",
    "pages",
    "paginate",
    "parse_event",
    "rate_limit",
    "upload_file",
    "upload_file_detailed",
    "verify_webhook",
    "was_replayed",
]
