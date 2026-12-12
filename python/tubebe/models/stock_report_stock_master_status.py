# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReportStockMasterStatus = Literal[
    "accepted", "failed", "not_applicable", "pending", "sending"
]

STOCK_REPORT_STOCK_MASTER_STATUS_VALUES: set[StockReportStockMasterStatus] = {
    "accepted",
    "failed",
    "not_applicable",
    "pending",
    "sending",
}


def check_stock_report_stock_master_status(value: str) -> StockReportStockMasterStatus:
    if value in STOCK_REPORT_STOCK_MASTER_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReportStockMasterStatus, value)
