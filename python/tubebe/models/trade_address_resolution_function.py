# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeAddressResolutionFunction = Literal[
    "claims", "deliveries", "invoices", "orders", "payments"
]

TRADE_ADDRESS_RESOLUTION_FUNCTION_VALUES: set[TradeAddressResolutionFunction] = {
    "claims",
    "deliveries",
    "invoices",
    "orders",
    "payments",
}


def check_trade_address_resolution_function(
    value: str,
) -> TradeAddressResolutionFunction:
    if value in TRADE_ADDRESS_RESOLUTION_FUNCTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeAddressResolutionFunction, value)
