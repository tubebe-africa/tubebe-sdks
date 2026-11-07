# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderAcceptLinesItemReason = Literal[
    "discontinued", "other", "out_of_stock", "partial_stock"
]

ORDER_ACCEPT_LINES_ITEM_REASON_VALUES: set[OrderAcceptLinesItemReason] = {
    "discontinued",
    "other",
    "out_of_stock",
    "partial_stock",
}


def check_order_accept_lines_item_reason(value: str) -> OrderAcceptLinesItemReason:
    if value in ORDER_ACCEPT_LINES_ITEM_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderAcceptLinesItemReason, value)
