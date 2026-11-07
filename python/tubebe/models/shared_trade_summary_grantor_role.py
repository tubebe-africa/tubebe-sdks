# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedTradeSummaryGrantorRole = Literal["buyer", "seller"]

SHARED_TRADE_SUMMARY_GRANTOR_ROLE_VALUES: set[SharedTradeSummaryGrantorRole] = {
    "buyer",
    "seller",
}


def check_shared_trade_summary_grantor_role(
    value: str,
) -> SharedTradeSummaryGrantorRole:
    if value in SHARED_TRADE_SUMMARY_GRANTOR_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedTradeSummaryGrantorRole, value)
