# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionSpendingCapState = Literal["none", "ok", "reached", "unknown", "warning"]

CONNECTION_SPENDING_CAP_STATE_VALUES: set[ConnectionSpendingCapState] = {
    "none",
    "ok",
    "reached",
    "unknown",
    "warning",
}


def check_connection_spending_cap_state(value: str) -> ConnectionSpendingCapState:
    if value in CONNECTION_SPENDING_CAP_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionSpendingCapState, value)
