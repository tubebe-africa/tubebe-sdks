# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListOrdersStatus = Literal[
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
]

LIST_ORDERS_STATUS_VALUES: set[ListOrdersStatus] = {
    "accepted",
    "cancelled",
    "closed",
    "fulfilled",
    "partially_fulfilled",
    "rejected",
    "submitted",
}


def check_list_orders_status(value: str) -> ListOrdersStatus:
    if value in LIST_ORDERS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListOrdersStatus, value)
