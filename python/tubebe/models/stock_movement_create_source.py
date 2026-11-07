# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementCreateSource = Literal["api", "app", "import"]

STOCK_MOVEMENT_CREATE_SOURCE_VALUES: set[StockMovementCreateSource] = {
    "api",
    "app",
    "import",
}


def check_stock_movement_create_source(value: str) -> StockMovementCreateSource:
    if value in STOCK_MOVEMENT_CREATE_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementCreateSource, value)
