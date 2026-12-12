# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReportStatus = Literal["accepted", "failed", "pending", "sending", "skipped"]

STOCK_REPORT_STATUS_VALUES: set[StockReportStatus] = {
    "accepted",
    "failed",
    "pending",
    "sending",
    "skipped",
}


def check_stock_report_status(value: str) -> StockReportStatus:
    if value in STOCK_REPORT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReportStatus, value)
