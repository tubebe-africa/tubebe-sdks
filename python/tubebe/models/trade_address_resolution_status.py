# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeAddressResolutionStatus = Literal["active", "redirected", "suspended"]

TRADE_ADDRESS_RESOLUTION_STATUS_VALUES: set[TradeAddressResolutionStatus] = {
    "active",
    "redirected",
    "suspended",
}


def check_trade_address_resolution_status(value: str) -> TradeAddressResolutionStatus:
    if value in TRADE_ADDRESS_RESOLUTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeAddressResolutionStatus, value)
