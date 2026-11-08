# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockAuthoritySwitchStatus = Literal["aborted", "completed", "switching"]

STOCK_AUTHORITY_SWITCH_STATUS_VALUES: set[StockAuthoritySwitchStatus] = {
    "aborted",
    "completed",
    "switching",
}


def check_stock_authority_switch_status(value: str) -> StockAuthoritySwitchStatus:
    if value in STOCK_AUTHORITY_SWITCH_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockAuthoritySwitchStatus, value)
