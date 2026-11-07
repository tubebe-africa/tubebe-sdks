# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInventoryExceptionsStatus = Literal["open", "resolved"]

LIST_INVENTORY_EXCEPTIONS_STATUS_VALUES: set[ListInventoryExceptionsStatus] = {
    "open",
    "resolved",
}


def check_list_inventory_exceptions_status(value: str) -> ListInventoryExceptionsStatus:
    if value in LIST_INVENTORY_EXCEPTIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInventoryExceptionsStatus, value)
