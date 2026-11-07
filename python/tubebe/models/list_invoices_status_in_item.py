# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvoicesStatusInItem = Literal[
    "draft", "issued", "paid", "rejected", "validated", "void"
]

LIST_INVOICES_STATUS_IN_ITEM_VALUES: set[ListInvoicesStatusInItem] = {
    "draft",
    "issued",
    "paid",
    "rejected",
    "validated",
    "void",
}


def check_list_invoices_status_in_item(value: str) -> ListInvoicesStatusInItem:
    if value in LIST_INVOICES_STATUS_IN_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvoicesStatusInItem, value)
