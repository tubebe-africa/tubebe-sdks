# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingSharingSharing = Literal["off", "on"]

TRACKING_SHARING_SHARING_VALUES: set[TrackingSharingSharing] = {
    "off",
    "on",
}


def check_tracking_sharing_sharing(value: str) -> TrackingSharingSharing:
    if value in TRACKING_SHARING_SHARING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingSharingSharing, value)
