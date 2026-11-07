# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingEventCreateType = Literal["delayed", "exception", "in_transit"]

TRACKING_EVENT_CREATE_TYPE_VALUES: set[TrackingEventCreateType] = {
    "delayed",
    "exception",
    "in_transit",
}


def check_tracking_event_create_type(value: str) -> TrackingEventCreateType:
    if value in TRACKING_EVENT_CREATE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingEventCreateType, value)
