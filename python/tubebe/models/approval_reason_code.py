# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalReasonCode = Literal[
    "not_needed", "other", "suspicious", "wrong_amount", "wrong_data"
]

APPROVAL_REASON_CODE_VALUES: set[ApprovalReasonCode] = {
    "not_needed",
    "other",
    "suspicious",
    "wrong_amount",
    "wrong_data",
}


def check_approval_reason_code(value: str) -> ApprovalReasonCode:
    if value in APPROVAL_REASON_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalReasonCode, value)
