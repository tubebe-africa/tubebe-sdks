# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionSpendingCapHistoryItemMode = Literal["alert", "pause"]

CONNECTION_SPENDING_CAP_HISTORY_ITEM_MODE_VALUES: set[
    ConnectionSpendingCapHistoryItemMode
] = {
    "alert",
    "pause",
}


def check_connection_spending_cap_history_item_mode(
    value: str,
) -> ConnectionSpendingCapHistoryItemMode:
    if value in CONNECTION_SPENDING_CAP_HISTORY_ITEM_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionSpendingCapHistoryItemMode, value)
