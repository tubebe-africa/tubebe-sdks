# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalOperationMethod = Literal["DELETE", "PATCH", "POST"]

APPROVAL_OPERATION_METHOD_VALUES: set[ApprovalOperationMethod] = {
    "DELETE",
    "PATCH",
    "POST",
}


def check_approval_operation_method(value: str) -> ApprovalOperationMethod:
    if value in APPROVAL_OPERATION_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalOperationMethod, value)
