# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalPolicyActionMethod = Literal["DELETE", "PATCH", "POST"]

APPROVAL_POLICY_ACTION_METHOD_VALUES: set[ApprovalPolicyActionMethod] = {
    "DELETE",
    "PATCH",
    "POST",
}


def check_approval_policy_action_method(value: str) -> ApprovalPolicyActionMethod:
    if value in APPROVAL_POLICY_ACTION_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalPolicyActionMethod, value)
