# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderStatus = Literal[
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
]

ORDER_STATUS_VALUES: set[OrderStatus] = {
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
}


def check_order_status(value: str) -> OrderStatus:
    if value in ORDER_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderStatus, value)
