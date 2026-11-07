# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementType = Literal[
    "adjustment",
    "count",
    "disposal",
    "quarantine",
    "receipt",
    "release",
    "return",
    "sale",
    "transfer_in",
    "transfer_out",
]

STOCK_MOVEMENT_TYPE_VALUES: set[StockMovementType] = {
    "adjustment",
    "count",
    "disposal",
    "quarantine",
    "receipt",
    "release",
    "return",
    "sale",
    "transfer_in",
    "transfer_out",
}


def check_stock_movement_type(value: str) -> StockMovementType:
    if value in STOCK_MOVEMENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementType, value)
