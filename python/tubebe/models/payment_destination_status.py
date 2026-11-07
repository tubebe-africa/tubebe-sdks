# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationStatus = Literal["active", "retired"]

PAYMENT_DESTINATION_STATUS_VALUES: set[PaymentDestinationStatus] = {
    "active",
    "retired",
}


def check_payment_destination_status(value: str) -> PaymentDestinationStatus:
    if value in PAYMENT_DESTINATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationStatus, value)
