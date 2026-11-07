# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderPromisedDatesReason = Literal[
    "buyer_request", "other", "supplier_delay", "transport"
]

ORDER_PROMISED_DATES_REASON_VALUES: set[OrderPromisedDatesReason] = {
    "buyer_request",
    "other",
    "supplier_delay",
    "transport",
}


def check_order_promised_dates_reason(value: str) -> OrderPromisedDatesReason:
    if value in ORDER_PROMISED_DATES_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderPromisedDatesReason, value)
