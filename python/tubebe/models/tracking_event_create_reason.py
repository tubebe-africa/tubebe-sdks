# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingEventCreateReason = Literal[
    "accident",
    "breakdown",
    "checkpoint",
    "loading",
    "other",
    "road_closure",
    "security",
    "traffic",
    "weather",
]

TRACKING_EVENT_CREATE_REASON_VALUES: set[TrackingEventCreateReason] = {
    "accident",
    "breakdown",
    "checkpoint",
    "loading",
    "other",
    "road_closure",
    "security",
    "traffic",
    "weather",
}


def check_tracking_event_create_reason(value: str) -> TrackingEventCreateReason:
    if value in TRACKING_EVENT_CREATE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingEventCreateReason, value)
