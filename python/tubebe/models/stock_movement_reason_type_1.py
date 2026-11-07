# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementReasonType1 = Literal[
    "correction",
    "damage",
    "expiry",
    "found",
    "loss",
    "opening",
    "other",
    "stocktake",
    "theft",
]

STOCK_MOVEMENT_REASON_TYPE_1_VALUES: set[StockMovementReasonType1] = {
    "correction",
    "damage",
    "expiry",
    "found",
    "loss",
    "opening",
    "other",
    "stocktake",
    "theft",
}


def check_stock_movement_reason_type_1(value: str) -> StockMovementReasonType1:
    if value in STOCK_MOVEMENT_REASON_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementReasonType1, value)
