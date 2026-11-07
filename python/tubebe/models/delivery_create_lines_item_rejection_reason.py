# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryCreateLinesItemRejectionReason = Literal[
    "damaged",
    "expired",
    "not_ordered",
    "other",
    "quality",
    "short_delivery",
    "short_shelf_life",
    "wrong_product",
]

DELIVERY_CREATE_LINES_ITEM_REJECTION_REASON_VALUES: set[
    DeliveryCreateLinesItemRejectionReason
] = {
    "damaged",
    "expired",
    "not_ordered",
    "other",
    "quality",
    "short_delivery",
    "short_shelf_life",
    "wrong_product",
}


def check_delivery_create_lines_item_rejection_reason(
    value: str,
) -> DeliveryCreateLinesItemRejectionReason:
    if value in DELIVERY_CREATE_LINES_ITEM_REJECTION_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryCreateLinesItemRejectionReason, value)
