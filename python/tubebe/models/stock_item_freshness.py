# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockItemFreshness = Literal["live", "stale", "synced", "unknown"]

STOCK_ITEM_FRESHNESS_VALUES: set[StockItemFreshness] = {
    "live",
    "stale",
    "synced",
    "unknown",
}


def check_stock_item_freshness(value: str) -> StockItemFreshness:
    if value in STOCK_ITEM_FRESHNESS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockItemFreshness, value)
