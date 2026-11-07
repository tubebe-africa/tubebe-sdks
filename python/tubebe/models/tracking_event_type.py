# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingEventType = Literal["delayed", "exception", "in_transit"]

TRACKING_EVENT_TYPE_VALUES: set[TrackingEventType] = {
    "delayed",
    "exception",
    "in_transit",
}


def check_tracking_event_type(value: str) -> TrackingEventType:
    if value in TRACKING_EVENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingEventType, value)
