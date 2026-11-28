# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentTrackingSharing = Literal["off", "on"]

SHIPMENT_TRACKING_SHARING_VALUES: set[ShipmentTrackingSharing] = {
    "off",
    "on",
}


def check_shipment_tracking_sharing(value: str) -> ShipmentTrackingSharing:
    if value in SHIPMENT_TRACKING_SHARING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentTrackingSharing, value)
