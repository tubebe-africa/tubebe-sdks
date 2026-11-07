# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkTimeline = Literal["1_3_months", "3_6_months", "exploring", "now"]

NETWORK_TIMELINE_VALUES: set[NetworkTimeline] = {
    "1_3_months",
    "3_6_months",
    "exploring",
    "now",
}


def check_network_timeline(value: str) -> NetworkTimeline:
    if value in NETWORK_TIMELINE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkTimeline, value)
