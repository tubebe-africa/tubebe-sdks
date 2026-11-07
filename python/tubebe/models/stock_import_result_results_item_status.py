# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockImportResultResultsItemStatus = Literal["duplicate", "recorded", "rejected"]

STOCK_IMPORT_RESULT_RESULTS_ITEM_STATUS_VALUES: set[
    StockImportResultResultsItemStatus
] = {
    "duplicate",
    "recorded",
    "rejected",
}


def check_stock_import_result_results_item_status(
    value: str,
) -> StockImportResultResultsItemStatus:
    if value in STOCK_IMPORT_RESULT_RESULTS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockImportResultResultsItemStatus, value)
