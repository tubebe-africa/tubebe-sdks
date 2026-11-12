# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionSpendingCapSummaryMode = Literal["alert", "pause"]

CONNECTION_SPENDING_CAP_SUMMARY_MODE_VALUES: set[ConnectionSpendingCapSummaryMode] = {
    "alert",
    "pause",
}


def check_connection_spending_cap_summary_mode(
    value: str,
) -> ConnectionSpendingCapSummaryMode:
    if value in CONNECTION_SPENDING_CAP_SUMMARY_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionSpendingCapSummaryMode, value)
