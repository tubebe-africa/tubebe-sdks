# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InventoryExceptionKind = Literal["late_count", "negative_available", "recalled_batch"]

INVENTORY_EXCEPTION_KIND_VALUES: set[InventoryExceptionKind] = {
    "late_count",
    "negative_available",
    "recalled_batch",
}


def check_inventory_exception_kind(value: str) -> InventoryExceptionKind:
    if value in INVENTORY_EXCEPTION_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InventoryExceptionKind, value)
