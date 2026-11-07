# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListTradingTermsRole = Literal["buyer", "supplier"]

LIST_TRADING_TERMS_ROLE_VALUES: set[ListTradingTermsRole] = {
    "buyer",
    "supplier",
}


def check_list_trading_terms_role(value: str) -> ListTradingTermsRole:
    if value in LIST_TRADING_TERMS_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListTradingTermsRole, value)
