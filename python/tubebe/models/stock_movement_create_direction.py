# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementCreateDirection = Literal["decrease", "increase"]

STOCK_MOVEMENT_CREATE_DIRECTION_VALUES: set[StockMovementCreateDirection] = {
    "decrease",
    "increase",
}


def check_stock_movement_create_direction(value: str) -> StockMovementCreateDirection:
    if value in STOCK_MOVEMENT_CREATE_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementCreateDirection, value)
