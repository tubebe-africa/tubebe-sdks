# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCostEstimateLinesItemKey = Literal["api_call", "connections"]

CONNECTION_COST_ESTIMATE_LINES_ITEM_KEY_VALUES: set[
    ConnectionCostEstimateLinesItemKey
] = {
    "api_call",
    "connections",
}


def check_connection_cost_estimate_lines_item_key(
    value: str,
) -> ConnectionCostEstimateLinesItemKey:
    if value in CONNECTION_COST_ESTIMATE_LINES_ITEM_KEY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCostEstimateLinesItemKey, value)
