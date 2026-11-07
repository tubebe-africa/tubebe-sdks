# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListShipmentsStatusInItem = Literal[
    "booked", "cancelled", "delivered", "dispatched", "exception", "in_transit"
]

LIST_SHIPMENTS_STATUS_IN_ITEM_VALUES: set[ListShipmentsStatusInItem] = {
    "booked",
    "cancelled",
    "delivered",
    "dispatched",
    "exception",
    "in_transit",
}


def check_list_shipments_status_in_item(value: str) -> ListShipmentsStatusInItem:
    if value in LIST_SHIPMENTS_STATUS_IN_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListShipmentsStatusInItem, value)
