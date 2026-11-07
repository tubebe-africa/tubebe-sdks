# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvoicesStatus = Literal["draft", "issued", "paid", "rejected", "validated", "void"]

LIST_INVOICES_STATUS_VALUES: set[ListInvoicesStatus] = {
    "draft",
    "issued",
    "paid",
    "rejected",
    "validated",
    "void",
}


def check_list_invoices_status(value: str) -> ListInvoicesStatus:
    if value in LIST_INVOICES_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvoicesStatus, value)
