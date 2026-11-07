# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderPromiseRevisionReason = Literal[
    "buyer_request", "other", "supplier_delay", "transport"
]

ORDER_PROMISE_REVISION_REASON_VALUES: set[OrderPromiseRevisionReason] = {
    "buyer_request",
    "other",
    "supplier_delay",
    "transport",
}


def check_order_promise_revision_reason(value: str) -> OrderPromiseRevisionReason:
    if value in ORDER_PROMISE_REVISION_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderPromiseRevisionReason, value)
