# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceEventSource = Literal["api", "consignment_action", "device_assignment"]

TRACE_EVENT_SOURCE_VALUES: set[TraceEventSource] = {
    "api",
    "consignment_action",
    "device_assignment",
}


def check_trace_event_source(value: str) -> TraceEventSource:
    if value in TRACE_EVENT_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceEventSource, value)
