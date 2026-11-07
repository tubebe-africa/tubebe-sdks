# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListStockMovementsType = Literal[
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

LIST_STOCK_MOVEMENTS_TYPE_VALUES: set[ListStockMovementsType] = {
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


def check_list_stock_movements_type(value: str) -> ListStockMovementsType:
    if value in LIST_STOCK_MOVEMENTS_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListStockMovementsType, value)
