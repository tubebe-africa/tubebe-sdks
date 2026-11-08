# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationStockSyncFreshness = Literal["stale", "synced", "unknown"]

LOCATION_STOCK_SYNC_FRESHNESS_VALUES: set[LocationStockSyncFreshness] = {
    "stale",
    "synced",
    "unknown",
}


def check_location_stock_sync_freshness(value: str) -> LocationStockSyncFreshness:
    if value in LOCATION_STOCK_SYNC_FRESHNESS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationStockSyncFreshness, value)
