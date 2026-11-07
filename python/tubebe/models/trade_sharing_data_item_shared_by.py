# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeSharingDataItemSharedBy = Literal["counterparty", "you"]

TRADE_SHARING_DATA_ITEM_SHARED_BY_VALUES: set[TradeSharingDataItemSharedBy] = {
    "counterparty",
    "you",
}


def check_trade_sharing_data_item_shared_by(value: str) -> TradeSharingDataItemSharedBy:
    if value in TRADE_SHARING_DATA_ITEM_SHARED_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeSharingDataItemSharedBy, value)
