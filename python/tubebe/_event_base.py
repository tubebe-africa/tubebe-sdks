# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The CloudEvent envelope the typed events share (hand-written; the per-type classes are generated in events.py)."""

from __future__ import annotations

import datetime
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any, Generic, NamedTuple, TypeVar

ObjectT = TypeVar("ObjectT")


@dataclass(frozen=True, kw_only=True)
class EventData(Generic[ObjectT]):
    """``data`` of an event: the object after the change."""

    object: ObjectT
    """The object after the change: a model from ``tubebe.models`` (``Order``, ``Shipment``, ...)."""
    previous_attributes: dict[str, Any] | None = None
    """Changed fields and their prior values, when the event carries them."""
    epcis: dict[str, Any] | None = None
    """For physical movements (``shipment.dispatched``, ``delivery.completed``): the EPCIS 2.0 event (JSON-LD)."""


@dataclass(frozen=True, kw_only=True)
class TubebeEvent(Generic[ObjectT]):
    """A CloudEvents 1.0 event as Tubebe delivers it. Branch on ``type`` (or the class) and ``tubebeschemaversion``.

    Deduplicate on ``id``: delivery is at least once. ``raw`` is the whole event as received.
    """

    id: str
    type: str
    source: str
    subject: str
    time: datetime.datetime
    data: EventData[ObjectT]
    tubebeorg: str
    """The organisation this delivery is addressed to."""
    tubebeenv: str
    """``sandbox`` or ``production``."""
    tubebeschemaversion: str = "1"
    """The version of this type's data schema the event was written with."""
    specversion: str = "1.0"
    datacontenttype: str = "application/json"
    tubebeversion: str | None = None
    tubebecorrelationid: str | None = None
    """Ties together every event one action caused (the ``X-Correlation-Id`` of the API call)."""
    tubebetradeid: str | None = None
    """The Trade Transaction ID, when the subject belongs to exactly one trade."""
    tubebedocnumber: str | None = None
    """The order, shipment or invoice number, when the subject has one."""
    dataschema: str | None = None
    raw: Mapping[str, Any] = field(default_factory=dict, repr=False, compare=False)


@dataclass(frozen=True, kw_only=True)
class UnknownEvent(TubebeEvent[dict[str, Any]]):
    """An event this SDK does not know: a type added after it was generated, or a ``tubebeschemaversion`` it does not
    describe. ``data.object`` is the plain dict. Ignore it, or update the SDK."""

    known: bool = False


class EventSpec(NamedTuple):
    """How one event type is parsed (generated in events.py)."""

    cls: type[TubebeEvent[Any]]
    parse_object: Callable[[Mapping[str, Any]], Any] | None
    """The model's ``from_dict``; None keeps ``data.object`` as a dict."""
    schema_version: int
