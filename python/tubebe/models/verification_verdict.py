# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

VerificationVerdict = Literal[
    "do_not_use", "invalid", "notice", "suspicious", "verified"
]

VERIFICATION_VERDICT_VALUES: set[VerificationVerdict] = {
    "do_not_use",
    "invalid",
    "notice",
    "suspicious",
    "verified",
}


def check_verification_verdict(value: str) -> VerificationVerdict:
    if value in VERIFICATION_VERDICT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(VerificationVerdict, value)
