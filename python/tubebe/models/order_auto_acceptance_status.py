# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderAutoAcceptanceStatus = Literal["accepted", "held", "pending"]

ORDER_AUTO_ACCEPTANCE_STATUS_VALUES: set[OrderAutoAcceptanceStatus] = {
    "accepted",
    "held",
    "pending",
}


def check_order_auto_acceptance_status(value: str) -> OrderAutoAcceptanceStatus:
    if value in ORDER_AUTO_ACCEPTANCE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderAutoAcceptanceStatus, value)
