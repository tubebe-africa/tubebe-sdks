# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsStatus = Literal["active", "ended"]

TRADING_TERMS_STATUS_VALUES: set[TradingTermsStatus] = {
    "active",
    "ended",
}


def check_trading_terms_status(value: str) -> TradingTermsStatus:
    if value in TRADING_TERMS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsStatus, value)
