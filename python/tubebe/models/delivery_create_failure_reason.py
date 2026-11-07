# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryCreateFailureReason = Literal[
    "damaged", "other", "receiver_absent", "refused", "wrong_address"
]

DELIVERY_CREATE_FAILURE_REASON_VALUES: set[DeliveryCreateFailureReason] = {
    "damaged",
    "other",
    "receiver_absent",
    "refused",
    "wrong_address",
}


def check_delivery_create_failure_reason(value: str) -> DeliveryCreateFailureReason:
    if value in DELIVERY_CREATE_FAILURE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryCreateFailureReason, value)
