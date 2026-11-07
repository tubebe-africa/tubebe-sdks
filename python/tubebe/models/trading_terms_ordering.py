# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsOrdering = Literal["open", "paused"]

TRADING_TERMS_ORDERING_VALUES: set[TradingTermsOrdering] = {
    "open",
    "paused",
}


def check_trading_terms_ordering(value: str) -> TradingTermsOrdering:
    if value in TRADING_TERMS_ORDERING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsOrdering, value)
