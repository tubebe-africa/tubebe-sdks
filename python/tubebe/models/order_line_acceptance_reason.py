# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderLineAcceptanceReason = Literal[
    "discontinued", "other", "out_of_stock", "partial_stock"
]

ORDER_LINE_ACCEPTANCE_REASON_VALUES: set[OrderLineAcceptanceReason] = {
    "discontinued",
    "other",
    "out_of_stock",
    "partial_stock",
}


def check_order_line_acceptance_reason(value: str) -> OrderLineAcceptanceReason:
    if value in ORDER_LINE_ACCEPTANCE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderLineAcceptanceReason, value)
