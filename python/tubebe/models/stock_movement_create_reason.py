# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementCreateReason = Literal[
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

STOCK_MOVEMENT_CREATE_REASON_VALUES: set[StockMovementCreateReason] = {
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


def check_stock_movement_create_reason(value: str) -> StockMovementCreateReason:
    if value in STOCK_MOVEMENT_CREATE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementCreateReason, value)
