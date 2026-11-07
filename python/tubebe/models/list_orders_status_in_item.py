# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListOrdersStatusInItem = Literal[
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
]

LIST_ORDERS_STATUS_IN_ITEM_VALUES: set[ListOrdersStatusInItem] = {
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
}


def check_list_orders_status_in_item(value: str) -> ListOrdersStatusInItem:
    if value in LIST_ORDERS_STATUS_IN_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListOrdersStatusInItem, value)
