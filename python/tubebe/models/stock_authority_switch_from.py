# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockAuthoritySwitchFrom = Literal["external", "tubebe"]

STOCK_AUTHORITY_SWITCH_FROM_VALUES: set[StockAuthoritySwitchFrom] = {
    "external",
    "tubebe",
}


def check_stock_authority_switch_from(value: str) -> StockAuthoritySwitchFrom:
    if value in STOCK_AUTHORITY_SWITCH_FROM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockAuthoritySwitchFrom, value)
