# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsCreateOrdering = Literal["open", "paused"]

TRADING_TERMS_CREATE_ORDERING_VALUES: set[TradingTermsCreateOrdering] = {
    "open",
    "paused",
}


def check_trading_terms_create_ordering(value: str) -> TradingTermsCreateOrdering:
    if value in TRADING_TERMS_CREATE_ORDERING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsCreateOrdering, value)
