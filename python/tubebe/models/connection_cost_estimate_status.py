# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCostEstimateStatus = Literal["available", "exempt", "unavailable"]

CONNECTION_COST_ESTIMATE_STATUS_VALUES: set[ConnectionCostEstimateStatus] = {
    "available",
    "exempt",
    "unavailable",
}


def check_connection_cost_estimate_status(value: str) -> ConnectionCostEstimateStatus:
    if value in CONNECTION_COST_ESTIMATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCostEstimateStatus, value)
