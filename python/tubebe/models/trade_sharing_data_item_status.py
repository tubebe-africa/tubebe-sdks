# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradeSharingDataItemStatus = Literal["active", "expired", "revoked", "suspended"]

TRADE_SHARING_DATA_ITEM_STATUS_VALUES: set[TradeSharingDataItemStatus] = {
    "active",
    "expired",
    "revoked",
    "suspended",
}


def check_trade_sharing_data_item_status(value: str) -> TradeSharingDataItemStatus:
    if value in TRADE_SHARING_DATA_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradeSharingDataItemStatus, value)
