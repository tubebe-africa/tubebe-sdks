# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderRemainderClosureClosedBy = Literal["buyer", "supplier"]

ORDER_REMAINDER_CLOSURE_CLOSED_BY_VALUES: set[OrderRemainderClosureClosedBy] = {
    "buyer",
    "supplier",
}


def check_order_remainder_closure_closed_by(
    value: str,
) -> OrderRemainderClosureClosedBy:
    if value in ORDER_REMAINDER_CLOSURE_CLOSED_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderRemainderClosureClosedBy, value)
