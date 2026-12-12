# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListEtimsItemsRegistered = Literal["false", "true"]

LIST_ETIMS_ITEMS_REGISTERED_VALUES: set[ListEtimsItemsRegistered] = {
    "false",
    "true",
}


def check_list_etims_items_registered(value: str) -> ListEtimsItemsRegistered:
    if value in LIST_ETIMS_ITEMS_REGISTERED_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListEtimsItemsRegistered, value)
