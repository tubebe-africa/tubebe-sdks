# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalTargetObject = Literal[
    "approval_policy",
    "invoice",
    "payment",
    "payment_destination",
    "trading_terms",
    "webhook_endpoint",
]

APPROVAL_TARGET_OBJECT_VALUES: set[ApprovalTargetObject] = {
    "approval_policy",
    "invoice",
    "payment",
    "payment_destination",
    "trading_terms",
    "webhook_endpoint",
}


def check_approval_target_object(value: str) -> ApprovalTargetObject:
    if value in APPROVAL_TARGET_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalTargetObject, value)
