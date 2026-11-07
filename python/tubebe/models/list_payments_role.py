# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListPaymentsRole = Literal["buyer", "supplier"]

LIST_PAYMENTS_ROLE_VALUES: set[ListPaymentsRole] = {
    "buyer",
    "supplier",
}


def check_list_payments_role(value: str) -> ListPaymentsRole:
    if value in LIST_PAYMENTS_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListPaymentsRole, value)
