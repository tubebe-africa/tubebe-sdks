# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReportObject = Literal["stock_report"]

STOCK_REPORT_OBJECT_VALUES: set[StockReportObject] = {
    "stock_report",
}


def check_stock_report_object(value: str) -> StockReportObject:
    if value in STOCK_REPORT_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReportObject, value)
