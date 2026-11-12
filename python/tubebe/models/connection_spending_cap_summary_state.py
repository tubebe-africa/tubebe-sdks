# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionSpendingCapSummaryState = Literal[
    "none", "ok", "reached", "unknown", "warning"
]

CONNECTION_SPENDING_CAP_SUMMARY_STATE_VALUES: set[ConnectionSpendingCapSummaryState] = {
    "none",
    "ok",
    "reached",
    "unknown",
    "warning",
}


def check_connection_spending_cap_summary_state(
    value: str,
) -> ConnectionSpendingCapSummaryState:
    if value in CONNECTION_SPENDING_CAP_SUMMARY_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionSpendingCapSummaryState, value)
