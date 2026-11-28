# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingMilestoneType = Literal[
    "booked",
    "cancelled",
    "delayed",
    "delivered",
    "dispatched",
    "exception",
    "in_transit",
]

TRACKING_MILESTONE_TYPE_VALUES: set[TrackingMilestoneType] = {
    "booked",
    "cancelled",
    "delayed",
    "delivered",
    "dispatched",
    "exception",
    "in_transit",
}


def check_tracking_milestone_type(value: str) -> TrackingMilestoneType:
    if value in TRACKING_MILESTONE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingMilestoneType, value)
