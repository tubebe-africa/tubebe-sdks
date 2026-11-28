# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingSessionStatus = Literal["ended", "open"]

TRACKING_SESSION_STATUS_VALUES: set[TrackingSessionStatus] = {
    "ended",
    "open",
}


def check_tracking_session_status(value: str) -> TrackingSessionStatus:
    if value in TRACKING_SESSION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingSessionStatus, value)
