# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListTradingTermsStatus = Literal["active", "ended"]

LIST_TRADING_TERMS_STATUS_VALUES: set[ListTradingTermsStatus] = {
    "active",
    "ended",
}


def check_list_trading_terms_status(value: str) -> ListTradingTermsStatus:
    if value in LIST_TRADING_TERMS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListTradingTermsStatus, value)
