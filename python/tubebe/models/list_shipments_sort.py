# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListShipmentsSort = Literal["-created_at", "-updated_at", "created_at", "updated_at"]

LIST_SHIPMENTS_SORT_VALUES: set[ListShipmentsSort] = {
    "-created_at",
    "-updated_at",
    "created_at",
    "updated_at",
}


def check_list_shipments_sort(value: str) -> ListShipmentsSort:
    if value in LIST_SHIPMENTS_SORT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListShipmentsSort, value)
