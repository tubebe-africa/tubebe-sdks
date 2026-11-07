# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInitiationStatus = Literal[
    "cancelled", "failed", "queued", "sending", "sent", "unknown"
]

PAYMENT_INITIATION_STATUS_VALUES: set[PaymentInitiationStatus] = {
    "cancelled",
    "failed",
    "queued",
    "sending",
    "sent",
    "unknown",
}


def check_payment_initiation_status(value: str) -> PaymentInitiationStatus:
    if value in PAYMENT_INITIATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInitiationStatus, value)
