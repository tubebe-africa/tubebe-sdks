# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsUpdateOrdering = Literal["open", "paused"]

TRADING_TERMS_UPDATE_ORDERING_VALUES: set[TradingTermsUpdateOrdering] = {
    "open",
    "paused",
}


def check_trading_terms_update_ordering(value: str) -> TradingTermsUpdateOrdering:
    if value in TRADING_TERMS_UPDATE_ORDERING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsUpdateOrdering, value)
