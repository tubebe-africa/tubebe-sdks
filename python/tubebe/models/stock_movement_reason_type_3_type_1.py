# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementReasonType3Type1 = Literal[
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

STOCK_MOVEMENT_REASON_TYPE_3_TYPE_1_VALUES: set[StockMovementReasonType3Type1] = {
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


def check_stock_movement_reason_type_3_type_1(
    value: str,
) -> StockMovementReasonType3Type1:
    if value in STOCK_MOVEMENT_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementReasonType3Type1, value)
