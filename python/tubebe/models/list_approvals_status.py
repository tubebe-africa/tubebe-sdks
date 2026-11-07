# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListApprovalsStatus = Literal[
    "approved", "cancelled", "executed", "expired", "pending", "rejected"
]

LIST_APPROVALS_STATUS_VALUES: set[ListApprovalsStatus] = {
    "approved",
    "cancelled",
    "executed",
    "expired",
    "pending",
    "rejected",
}


def check_list_approvals_status(value: str) -> ListApprovalsStatus:
    if value in LIST_APPROVALS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListApprovalsStatus, value)
