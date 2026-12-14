# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationSecureCodeType3Type1 = Literal[
    "already_used",
    "first",
    "locked",
    "mismatch",
    "none",
    "used_at_dispensing",
    "used_by_you",
]

CONSUMER_VERIFICATION_SECURE_CODE_TYPE_3_TYPE_1_VALUES: set[
    ConsumerVerificationSecureCodeType3Type1
] = {
    "already_used",
    "first",
    "locked",
    "mismatch",
    "none",
    "used_at_dispensing",
    "used_by_you",
}


def check_consumer_verification_secure_code_type_3_type_1(
    value: str,
) -> ConsumerVerificationSecureCodeType3Type1:
    if value in CONSUMER_VERIFICATION_SECURE_CODE_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationSecureCodeType3Type1, value)
