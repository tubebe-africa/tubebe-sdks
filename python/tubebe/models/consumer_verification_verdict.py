# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationVerdict = Literal[
    "do_not_use", "invalid", "notice", "suspicious", "unknown", "verified"
]

CONSUMER_VERIFICATION_VERDICT_VALUES: set[ConsumerVerificationVerdict] = {
    "do_not_use",
    "invalid",
    "notice",
    "suspicious",
    "unknown",
    "verified",
}


def check_consumer_verification_verdict(value: str) -> ConsumerVerificationVerdict:
    if value in CONSUMER_VERIFICATION_VERDICT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationVerdict, value)
