# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListTradesStatus = Literal["cancelled", "completed", "open"]

LIST_TRADES_STATUS_VALUES: set[ListTradesStatus] = {
    "cancelled",
    "completed",
    "open",
}


def check_list_trades_status(value: str) -> ListTradesStatus:
    if value in LIST_TRADES_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListTradesStatus, value)
