# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockKRAType = Literal[
    "01", "02", "03", "04", "05", "06", "11", "12", "13", "14", "15", "16"
]

STOCK_KRA_TYPE_VALUES: set[StockKRAType] = {
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
}


def check_stock_kra_type(value: str) -> StockKRAType:
    if value in STOCK_KRA_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockKRAType, value)
