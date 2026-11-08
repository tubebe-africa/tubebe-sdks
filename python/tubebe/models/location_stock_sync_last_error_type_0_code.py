# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationStockSyncLastErrorType0Code = Literal["sync_failed"]

LOCATION_STOCK_SYNC_LAST_ERROR_TYPE_0_CODE_VALUES: set[
    LocationStockSyncLastErrorType0Code
] = {
    "sync_failed",
}


def check_location_stock_sync_last_error_type_0_code(
    value: str,
) -> LocationStockSyncLastErrorType0Code:
    if value in LOCATION_STOCK_SYNC_LAST_ERROR_TYPE_0_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationStockSyncLastErrorType0Code, value)
