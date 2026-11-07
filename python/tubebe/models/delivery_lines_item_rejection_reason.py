# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryLinesItemRejectionReason = Literal[
    "damaged",
    "expired",
    "not_ordered",
    "other",
    "quality",
    "short_delivery",
    "short_shelf_life",
    "wrong_product",
]

DELIVERY_LINES_ITEM_REJECTION_REASON_VALUES: set[DeliveryLinesItemRejectionReason] = {
    "damaged",
    "expired",
    "not_ordered",
    "other",
    "quality",
    "short_delivery",
    "short_shelf_life",
    "wrong_product",
}


def check_delivery_lines_item_rejection_reason(
    value: str,
) -> DeliveryLinesItemRejectionReason:
    if value in DELIVERY_LINES_ITEM_REJECTION_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryLinesItemRejectionReason, value)
