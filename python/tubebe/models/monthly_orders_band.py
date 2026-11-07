# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

MonthlyOrdersBand = Literal["200_1000", "50_200", "over_1000", "under_50"]

MONTHLY_ORDERS_BAND_VALUES: set[MonthlyOrdersBand] = {
    "200_1000",
    "50_200",
    "over_1000",
    "under_50",
}


def check_monthly_orders_band(value: str) -> MonthlyOrdersBand:
    if value in MONTHLY_ORDERS_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(MonthlyOrdersBand, value)
