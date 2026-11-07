# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

UsageSummaryMetersItemStatus = Literal["approved", "proposed"]

USAGE_SUMMARY_METERS_ITEM_STATUS_VALUES: set[UsageSummaryMetersItemStatus] = {
    "approved",
    "proposed",
}


def check_usage_summary_meters_item_status(value: str) -> UsageSummaryMetersItemStatus:
    if value in USAGE_SUMMARY_METERS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(UsageSummaryMetersItemStatus, value)
