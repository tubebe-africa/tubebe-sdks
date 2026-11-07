# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderCancelledBy = Literal["buyer", "supplier"]

ORDER_CANCELLED_BY_VALUES: set[OrderCancelledBy] = {
    "buyer",
    "supplier",
}


def check_order_cancelled_by(value: str) -> OrderCancelledBy:
    if value in ORDER_CANCELLED_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderCancelledBy, value)
