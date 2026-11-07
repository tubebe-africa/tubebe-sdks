# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockMovementSource = Literal["api", "app", "import", "system"]

STOCK_MOVEMENT_SOURCE_VALUES: set[StockMovementSource] = {
    "api",
    "app",
    "import",
    "system",
}


def check_stock_movement_source(value: str) -> StockMovementSource:
    if value in STOCK_MOVEMENT_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockMovementSource, value)
