# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentStatus = Literal[
    "booked", "cancelled", "delivered", "dispatched", "exception", "in_transit"
]

SHIPMENT_STATUS_VALUES: set[ShipmentStatus] = {
    "booked",
    "cancelled",
    "delivered",
    "dispatched",
    "exception",
    "in_transit",
}


def check_shipment_status(value: str) -> ShipmentStatus:
    if value in SHIPMENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentStatus, value)
