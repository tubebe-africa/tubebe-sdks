# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvoicesRole = Literal["buyer", "seller"]

LIST_INVOICES_ROLE_VALUES: set[ListInvoicesRole] = {
    "buyer",
    "seller",
}


def check_list_invoices_role(value: str) -> ListInvoicesRole:
    if value in LIST_INVOICES_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvoicesRole, value)
