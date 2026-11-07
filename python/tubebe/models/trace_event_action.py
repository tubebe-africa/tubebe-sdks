# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceEventAction = Literal["ADD", "DELETE", "OBSERVE"]

TRACE_EVENT_ACTION_VALUES: set[TraceEventAction] = {
    "ADD",
    "DELETE",
    "OBSERVE",
}


def check_trace_event_action(value: str) -> TraceEventAction:
    if value in TRACE_EVENT_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceEventAction, value)
