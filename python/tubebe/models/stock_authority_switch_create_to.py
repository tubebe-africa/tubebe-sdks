# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockAuthoritySwitchCreateTo = Literal["external", "tubebe"]

STOCK_AUTHORITY_SWITCH_CREATE_TO_VALUES: set[StockAuthoritySwitchCreateTo] = {
    "external",
    "tubebe",
}


def check_stock_authority_switch_create_to(value: str) -> StockAuthoritySwitchCreateTo:
    if value in STOCK_AUTHORITY_SWITCH_CREATE_TO_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockAuthoritySwitchCreateTo, value)
