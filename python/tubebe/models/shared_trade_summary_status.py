# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedTradeSummaryStatus = Literal["cancelled", "completed", "open"]

SHARED_TRADE_SUMMARY_STATUS_VALUES: set[SharedTradeSummaryStatus] = {
    "cancelled",
    "completed",
    "open",
}


def check_shared_trade_summary_status(value: str) -> SharedTradeSummaryStatus:
    if value in SHARED_TRADE_SUMMARY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedTradeSummaryStatus, value)
