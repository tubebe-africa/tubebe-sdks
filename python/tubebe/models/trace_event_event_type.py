# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceEventEventType = Literal["AggregationEvent", "AssociationEvent", "ObjectEvent"]

TRACE_EVENT_EVENT_TYPE_VALUES: set[TraceEventEventType] = {
    "AggregationEvent",
    "AssociationEvent",
    "ObjectEvent",
}


def check_trace_event_event_type(value: str) -> TraceEventEventType:
    if value in TRACE_EVENT_EVENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceEventEventType, value)
