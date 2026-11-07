# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryCreateStatus = Literal["completed", "failed", "partially_completed"]

DELIVERY_CREATE_STATUS_VALUES: set[DeliveryCreateStatus] = {
    "completed",
    "failed",
    "partially_completed",
}


def check_delivery_create_status(value: str) -> DeliveryCreateStatus:
    if value in DELIVERY_CREATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryCreateStatus, value)
