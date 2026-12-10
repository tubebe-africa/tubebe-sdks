# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListOrderDraftsSort = Literal["-updated_at", "updated_at"]

LIST_ORDER_DRAFTS_SORT_VALUES: set[ListOrderDraftsSort] = {
    "-updated_at",
    "updated_at",
}


def check_list_order_drafts_sort(value: str) -> ListOrderDraftsSort:
    if value in LIST_ORDER_DRAFTS_SORT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListOrderDraftsSort, value)
