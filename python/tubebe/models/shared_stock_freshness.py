# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedStockFreshness = Literal["live", "stale", "synced", "unknown"]

SHARED_STOCK_FRESHNESS_VALUES: set[SharedStockFreshness] = {
    "live",
    "stale",
    "synced",
    "unknown",
}


def check_shared_stock_freshness(value: str) -> SharedStockFreshness:
    if value in SHARED_STOCK_FRESHNESS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedStockFreshness, value)
