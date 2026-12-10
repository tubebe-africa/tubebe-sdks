# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationStatus = Literal[
    "dispensed", "expired", "issued", "not_active", "recalled", "unknown"
]

CONSUMER_VERIFICATION_STATUS_VALUES: set[ConsumerVerificationStatus] = {
    "dispensed",
    "expired",
    "issued",
    "not_active",
    "recalled",
    "unknown",
}


def check_consumer_verification_status(value: str) -> ConsumerVerificationStatus:
    if value in CONSUMER_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationStatus, value)
