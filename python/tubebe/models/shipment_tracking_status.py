# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentTrackingStatus = Literal[
    "booked", "cancelled", "delivered", "dispatched", "exception", "in_transit"
]

SHIPMENT_TRACKING_STATUS_VALUES: set[ShipmentTrackingStatus] = {
    "booked",
    "cancelled",
    "delivered",
    "dispatched",
    "exception",
    "in_transit",
}


def check_shipment_tracking_status(value: str) -> ShipmentTrackingStatus:
    if value in SHIPMENT_TRACKING_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentTrackingStatus, value)
