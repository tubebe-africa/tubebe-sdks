# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryFailureReason = Literal[
    "damaged", "other", "receiver_absent", "refused", "wrong_address"
]

DELIVERY_FAILURE_REASON_VALUES: set[DeliveryFailureReason] = {
    "damaged",
    "other",
    "receiver_absent",
    "refused",
    "wrong_address",
}


def check_delivery_failure_reason(value: str) -> DeliveryFailureReason:
    if value in DELIVERY_FAILURE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryFailureReason, value)
