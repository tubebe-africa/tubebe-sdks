# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeAddressResolutionKind = Literal["function", "location", "organization"]

TRADE_ADDRESS_RESOLUTION_KIND_VALUES: set[TradeAddressResolutionKind] = {
    "function",
    "location",
    "organization",
}


def check_trade_address_resolution_kind(value: str) -> TradeAddressResolutionKind:
    if value in TRADE_ADDRESS_RESOLUTION_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeAddressResolutionKind, value)
