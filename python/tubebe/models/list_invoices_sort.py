# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvoicesSort = Literal[
    "-created_at",
    "-due_date",
    "-total",
    "-updated_at",
    "created_at",
    "due_date",
    "total",
    "updated_at",
]

LIST_INVOICES_SORT_VALUES: set[ListInvoicesSort] = {
    "-created_at",
    "-due_date",
    "-total",
    "-updated_at",
    "created_at",
    "due_date",
    "total",
    "updated_at",
}


def check_list_invoices_sort(value: str) -> ListInvoicesSort:
    if value in LIST_INVOICES_SORT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvoicesSort, value)
