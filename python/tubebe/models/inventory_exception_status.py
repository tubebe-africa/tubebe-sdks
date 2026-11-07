# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InventoryExceptionStatus = Literal["open", "resolved"]

INVENTORY_EXCEPTION_STATUS_VALUES: set[InventoryExceptionStatus] = {
    "open",
    "resolved",
}


def check_inventory_exception_status(value: str) -> InventoryExceptionStatus:
    if value in INVENTORY_EXCEPTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InventoryExceptionStatus, value)
