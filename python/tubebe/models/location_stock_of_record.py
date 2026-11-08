# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationStockOfRecord = Literal["external", "tubebe"]

LOCATION_STOCK_OF_RECORD_VALUES: set[LocationStockOfRecord] = {
    "external",
    "tubebe",
}


def check_location_stock_of_record(value: str) -> LocationStockOfRecord:
    if value in LOCATION_STOCK_OF_RECORD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationStockOfRecord, value)
