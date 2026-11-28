# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingSharingUpdateSharing = Literal["off", "on"]

TRACKING_SHARING_UPDATE_SHARING_VALUES: set[TrackingSharingUpdateSharing] = {
    "off",
    "on",
}


def check_tracking_sharing_update_sharing(value: str) -> TrackingSharingUpdateSharing:
    if value in TRACKING_SHARING_UPDATE_SHARING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingSharingUpdateSharing, value)
