# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

VerificationPurpose = Literal["dispensing", "inspection", "other", "receiving"]

VERIFICATION_PURPOSE_VALUES: set[VerificationPurpose] = {
    "dispensing",
    "inspection",
    "other",
    "receiving",
}


def check_verification_purpose(value: str) -> VerificationPurpose:
    if value in VERIFICATION_PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(VerificationPurpose, value)
