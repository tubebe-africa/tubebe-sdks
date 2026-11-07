# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementCreateType = Literal[
    "adjustment",
    "count",
    "disposal",
    "quarantine",
    "receipt",
    "release",
    "return",
    "sale",
]

STOCK_MOVEMENT_CREATE_TYPE_VALUES: set[StockMovementCreateType] = {
    "adjustment",
    "count",
    "disposal",
    "quarantine",
    "receipt",
    "release",
    "return",
    "sale",
}


def check_stock_movement_create_type(value: str) -> StockMovementCreateType:
    if value in STOCK_MOVEMENT_CREATE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementCreateType, value)
