# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderRemainderClosureReason = Literal["buyer_request", "other", "will_not_follow"]

ORDER_REMAINDER_CLOSURE_REASON_VALUES: set[OrderRemainderClosureReason] = {
    "buyer_request",
    "other",
    "will_not_follow",
}


def check_order_remainder_closure_reason(value: str) -> OrderRemainderClosureReason:
    if value in ORDER_REMAINDER_CLOSURE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderRemainderClosureReason, value)
