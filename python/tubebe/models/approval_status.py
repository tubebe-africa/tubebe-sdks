# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalStatus = Literal[
    "approved", "cancelled", "executed", "expired", "pending", "rejected"
]

APPROVAL_STATUS_VALUES: set[ApprovalStatus] = {
    "approved",
    "cancelled",
    "executed",
    "expired",
    "pending",
    "rejected",
}


def check_approval_status(value: str) -> ApprovalStatus:
    if value in APPROVAL_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalStatus, value)
