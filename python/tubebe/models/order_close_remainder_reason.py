# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderCloseRemainderReason = Literal["buyer_request", "other", "will_not_follow"]

ORDER_CLOSE_REMAINDER_REASON_VALUES: set[OrderCloseRemainderReason] = {
    "buyer_request",
    "other",
    "will_not_follow",
}


def check_order_close_remainder_reason(value: str) -> OrderCloseRemainderReason:
    if value in ORDER_CLOSE_REMAINDER_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderCloseRemainderReason, value)
