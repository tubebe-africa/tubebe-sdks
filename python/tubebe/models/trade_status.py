# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeStatus = Literal["cancelled", "completed", "open"]

TRADE_STATUS_VALUES: set[TradeStatus] = {
    "cancelled",
    "completed",
    "open",
}


def check_trade_status(value: str) -> TradeStatus:
    if value in TRADE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeStatus, value)
