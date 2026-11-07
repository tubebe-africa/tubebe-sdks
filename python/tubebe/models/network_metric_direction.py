# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMetricDirection = Literal["both", "inbound", "internal", "none", "outbound"]

NETWORK_METRIC_DIRECTION_VALUES: set[NetworkMetricDirection] = {
    "both",
    "inbound",
    "internal",
    "none",
    "outbound",
}


def check_network_metric_direction(value: str) -> NetworkMetricDirection:
    if value in NETWORK_METRIC_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMetricDirection, value)
