# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Webhook signature verification and typed events.

The signing scheme is the API's (the developer portal's Events page)::

    Tubebe-Signature: t=<unix seconds>,v1=<hex HMAC-SHA256(secret, "<t>.<raw body>")>[,v1=<same, previous secret>]

For 24 hours after a secret rotation the header carries two ``v1`` values (new, then old).

    event = tubebe.verify_webhook(request.get_data(), request.headers.get("Tubebe-Signature"), secret)
    if isinstance(event, tubebe.events.OrderAcceptedEvent):
        print(event.data.object.status)
"""

from __future__ import annotations

import datetime
import hashlib
import hmac
import json
import re
import time
from collections.abc import Iterable, Mapping
from typing import Any, Literal, cast

from ._event_base import EventData, UnknownEvent
from .events import EVENTS, WebhookEvent
from .exceptions import TubebeError

DEFAULT_TOLERANCE_SECONDS = 300
"""How far ``t`` may be from the receiver's clock, either way: 5 minutes, as the API requires."""

WebhookErrorCode = Literal[
    "missing_header",  # no Tubebe-Signature header
    "malformed_header",  # no single integer t
    "no_signature",  # no v1 value
    "signature_mismatch",  # no v1 value matches any secret (wrong secret, or the body or t was changed)
    "timestamp_outside_tolerance",  # t is further from the receiver's clock than the tolerance
    "invalid_event",  # signed, but not a CloudEvent (parse_event)
]


class WebhookVerificationError(TubebeError):
    """A webhook delivery that must not be trusted. Answer it with a 4xx (Tubebe retries) and log ``code``."""

    code: WebhookErrorCode
    """Why it was refused. Stable: branch on it."""
    timestamp: int | None
    """The header's ``t``, when it had one."""

    def __init__(self, code: WebhookErrorCode, message: str, timestamp: int | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.timestamp = timestamp


_TIMESTAMP = re.compile(r"^\d{1,12}$")
_HEX = re.compile(r"^[0-9a-fA-F]{64}$")


def parse_signature_header(header: str | None) -> tuple[int, list[str]]:
    """The ``t`` and the ``v1`` values of a Tubebe-Signature header. Unknown keys (a future scheme) are ignored."""
    if header is None or not header.strip():
        raise WebhookVerificationError("missing_header", "No Tubebe-Signature header: this is not a signed Tubebe delivery.")
    ts: list[str] = []
    signatures: list[str] = []
    for part in header.split(","):
        key, sep, value = part.partition("=")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if key == "t":
            ts.append(value)
        elif key == "v1":
            signatures.append(value)
    if len(ts) != 1 or not _TIMESTAMP.match(ts[0]):
        raise WebhookVerificationError(
            "malformed_header", "The Tubebe-Signature header has no single Unix-seconds timestamp (t=)."
        )
    timestamp = int(ts[0])
    if not signatures:
        raise WebhookVerificationError("no_signature", "The Tubebe-Signature header has no v1 signature.", timestamp)
    return timestamp, signatures


def verify_webhook(
    payload: bytes | bytearray | memoryview | str,
    header: str | None,
    secrets: str | Iterable[str],
    *,
    tolerance: int = DEFAULT_TOLERANCE_SECONDS,
    now: float | None = None,
) -> WebhookEvent:
    """Verify a webhook delivery and return its typed event.

    - ``payload``: the request body exactly as received, before any JSON parsing (Flask ``request.get_data()``,
      Django ``request.body``, FastAPI ``await request.body()``).
    - ``header``: the ``Tubebe-Signature`` header.
    - ``secrets``: the endpoint's signing secret (``whsec_…``), or several. The delivery is accepted when any ``v1``
      value matches any secret, so a rotation needs no code change.
    - ``tolerance``: seconds ``t`` may be from now, either way (default 300). ``now``: Unix seconds, for tests.

    Compares in constant time. Raises ``WebhookVerificationError`` (branch on ``code``); never returns an unverified
    event. Deduplicate on ``event.id``: delivery is at least once.
    """
    keys = [secrets] if isinstance(secrets, str) else list(secrets)
    if not keys or any(not isinstance(k, str) or not k for k in keys):
        raise ValueError("verify_webhook: pass the endpoint's signing secret (whsec_…), or several during a rotation")
    if tolerance < 0:
        raise ValueError("verify_webhook: tolerance must be 0 or more")
    timestamp, signatures = parse_signature_header(header)
    body = payload.encode("utf-8") if isinstance(payload, str) else bytes(payload)
    signed = str(timestamp).encode("ascii") + b"." + body
    given = [s.lower() for s in signatures if _HEX.match(s)]
    match = False
    for key in keys:
        expected = hmac.new(key.encode("utf-8"), signed, hashlib.sha256).hexdigest()
        for sig in given:  # every value is compared, whatever matched before
            match = hmac.compare_digest(expected, sig) or match
    if not match:
        raise WebhookVerificationError(
            "signature_mismatch",
            "No v1 signature matches the secret: check it is this endpoint's secret, and verify the raw body as received.",
            timestamp,
        )
    current = int(time.time() if now is None else now)
    if abs(current - timestamp) > tolerance:
        raise WebhookVerificationError(
            "timestamp_outside_tolerance",
            f"The delivery was signed at {timestamp}, more than {tolerance} s from this clock: a replay, or a clock out"
            " of sync (use NTP).",
            timestamp,
        )
    return parse_event(body)


def _time(value: Any) -> datetime.datetime:
    if not isinstance(value, str):
        raise WebhookVerificationError("invalid_event", "The event has no time.")
    try:
        return datetime.datetime.fromisoformat(value)
    except ValueError as err:
        raise WebhookVerificationError("invalid_event", f"The event's time {value!r} is not RFC 3339.") from err


def parse_event(payload: object) -> WebhookEvent:
    """Parse a CloudEvent (a verified webhook body, or an item of ``GET /events``) into a typed event.

    It does not verify anything: use ``verify_webhook`` for deliveries. ``payload`` is the JSON body, a dict, or a
    ``tubebe.models.Event``. A type or ``tubebeschemaversion`` this SDK does not know gives an ``UnknownEvent``.
    Raises ``WebhookVerificationError`` with code ``invalid_event`` when it is not a Tubebe CloudEvent, or when
    ``data.object`` does not match the type's schema.
    """
    if isinstance(payload, (bytes, bytearray, memoryview, str)):
        try:
            text = payload if isinstance(payload, str) else bytes(payload).decode("utf-8")
            value: Any = json.loads(text)
        except (UnicodeDecodeError, ValueError) as err:
            raise WebhookVerificationError("invalid_event", "The body is not JSON (UTF-8).") from err
    elif isinstance(payload, Mapping):
        value = payload
    elif callable(to_dict := getattr(payload, "to_dict", None)):
        value = to_dict()  # tubebe.models.Event, from GET /events
    else:
        raise TypeError(f"parse_event: cannot parse {type(payload).__name__}")
    if not isinstance(value, Mapping):
        raise WebhookVerificationError("invalid_event", "The body is not a CloudEvent (a JSON object).")
    e = cast(Mapping[str, Any], value)
    if e.get("specversion") != "1.0" or not isinstance(e.get("id"), str) or not isinstance(e.get("type"), str):
        raise WebhookVerificationError("invalid_event", "The body is not a CloudEvent 1.0 (specversion, id, type).")
    data = e.get("data")
    if not isinstance(data, Mapping) or not isinstance(data.get("object"), Mapping):
        raise WebhookVerificationError("invalid_event", "The event has no data.object.")
    obj = cast(Mapping[str, Any], data["object"])
    # An event stored before 2026-10 has no tubebeschemaversion: it is version 1.
    version = str(e.get("tubebeschemaversion") or "1")
    spec = EVENTS.get(cast(str, e["type"]))
    common: dict[str, Any] = {
        "id": e["id"],
        "type": e["type"],
        "source": str(e.get("source", "")),
        "subject": str(e.get("subject", "")),
        "time": _time(e.get("time")),
        "tubebeorg": str(e.get("tubebeorg", "")),
        "tubebeenv": str(e.get("tubebeenv", "")),
        "tubebeschemaversion": version,
        "specversion": "1.0",
        "datacontenttype": str(e.get("datacontenttype", "application/json")),
        "tubebeversion": e.get("tubebeversion"),
        "tubebecorrelationid": e.get("tubebecorrelationid"),
        "tubebetradeid": e.get("tubebetradeid"),
        "tubebedocnumber": e.get("tubebedocnumber"),
        "dataschema": e.get("dataschema"),
        "raw": e,
    }
    previous = data.get("previous_attributes")
    epcis = data.get("epcis")
    extra = {
        "previous_attributes": dict(previous) if isinstance(previous, Mapping) else None,
        "epcis": dict(epcis) if isinstance(epcis, Mapping) else None,
    }
    if spec is None or str(spec.schema_version) != version:
        return UnknownEvent(**common, data=EventData(object=dict(obj), **extra))
    try:
        parsed = spec.parse_object(obj) if spec.parse_object else dict(obj)
    except (KeyError, TypeError, ValueError, AttributeError) as err:
        raise WebhookVerificationError(
            "invalid_event", f"data.object of {e['type']} does not match its schema: {err!r}"
        ) from err
    return cast(WebhookEvent, spec.cls(**common, data=EventData(object=parsed, **extra)))
