# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedDeliverySummaryStatus = Literal["completed", "failed", "partially_completed"]

SHARED_DELIVERY_SUMMARY_STATUS_VALUES: set[SharedDeliverySummaryStatus] = {
    "completed",
    "failed",
    "partially_completed",
}


def check_shared_delivery_summary_status(value: str) -> SharedDeliverySummaryStatus:
    if value in SHARED_DELIVERY_SUMMARY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedDeliverySummaryStatus, value)
