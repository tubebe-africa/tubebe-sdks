# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryStatus = Literal["completed", "failed", "partially_completed"]

DELIVERY_STATUS_VALUES: set[DeliveryStatus] = {
    "completed",
    "failed",
    "partially_completed",
}


def check_delivery_status(value: str) -> DeliveryStatus:
    if value in DELIVERY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryStatus, value)
