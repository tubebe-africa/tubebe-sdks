# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationVersionVerificationStatus = Literal[
    "cooling_off",
    "pending_confirmation",
    "pending_verification",
    "rejected",
    "superseded",
    "verified",
]

PAYMENT_DESTINATION_VERSION_VERIFICATION_STATUS_VALUES: set[
    PaymentDestinationVersionVerificationStatus
] = {
    "cooling_off",
    "pending_confirmation",
    "pending_verification",
    "rejected",
    "superseded",
    "verified",
}


def check_payment_destination_version_verification_status(
    value: str,
) -> PaymentDestinationVersionVerificationStatus:
    if value in PAYMENT_DESTINATION_VERSION_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationVersionVerificationStatus, value)
