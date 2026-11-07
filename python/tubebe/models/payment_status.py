# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentStatus = Literal[
    "awaiting_payment",
    "cancelled",
    "disputed",
    "expired",
    "failed",
    "partially_verified",
    "pending_review",
    "provider_confirmed",
    "received_unverified",
    "recheck_verified",
    "refunded",
    "requested",
    "reversed",
    "settled",
]

PAYMENT_STATUS_VALUES: set[PaymentStatus] = {
    "awaiting_payment",
    "cancelled",
    "disputed",
    "expired",
    "failed",
    "partially_verified",
    "pending_review",
    "provider_confirmed",
    "received_unverified",
    "recheck_verified",
    "refunded",
    "requested",
    "reversed",
    "settled",
}


def check_payment_status(value: str) -> PaymentStatus:
    if value in PAYMENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentStatus, value)
