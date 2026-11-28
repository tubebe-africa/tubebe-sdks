# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingSessionEndReason = Literal[
    "cancelled", "delivered", "expired", "failed", "sharing_off", "stopped"
]

TRACKING_SESSION_END_REASON_VALUES: set[TrackingSessionEndReason] = {
    "cancelled",
    "delivered",
    "expired",
    "failed",
    "sharing_off",
    "stopped",
}


def check_tracking_session_end_reason(value: str) -> TrackingSessionEndReason:
    if value in TRACKING_SESSION_END_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingSessionEndReason, value)
