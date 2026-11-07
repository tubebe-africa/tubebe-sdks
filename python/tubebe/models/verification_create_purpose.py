# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

VerificationCreatePurpose = Literal["dispensing", "inspection", "other", "receiving"]

VERIFICATION_CREATE_PURPOSE_VALUES: set[VerificationCreatePurpose] = {
    "dispensing",
    "inspection",
    "other",
    "receiving",
}


def check_verification_create_purpose(value: str) -> VerificationCreatePurpose:
    if value in VERIFICATION_CREATE_PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(VerificationCreatePurpose, value)
