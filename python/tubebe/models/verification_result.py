# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

VerificationResult = Literal["invalid", "pending", "valid"]

VERIFICATION_RESULT_VALUES: set[VerificationResult] = {
    "invalid",
    "pending",
    "valid",
}


def check_verification_result(value: str) -> VerificationResult:
    if value in VERIFICATION_RESULT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(VerificationResult, value)
