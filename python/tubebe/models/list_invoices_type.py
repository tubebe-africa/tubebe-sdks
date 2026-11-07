# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvoicesType = Literal["commercial", "credit_note"]

LIST_INVOICES_TYPE_VALUES: set[ListInvoicesType] = {
    "commercial",
    "credit_note",
}


def check_list_invoices_type(value: str) -> ListInvoicesType:
    if value in LIST_INVOICES_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvoicesType, value)
