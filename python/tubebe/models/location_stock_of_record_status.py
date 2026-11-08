# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationStockOfRecordStatus = Literal["active", "switching"]

LOCATION_STOCK_OF_RECORD_STATUS_VALUES: set[LocationStockOfRecordStatus] = {
    "active",
    "switching",
}


def check_location_stock_of_record_status(value: str) -> LocationStockOfRecordStatus:
    if value in LOCATION_STOCK_OF_RECORD_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationStockOfRecordStatus, value)
