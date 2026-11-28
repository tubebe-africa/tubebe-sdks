# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentTrackingPrecision = Literal["none", "precise"]

SHIPMENT_TRACKING_PRECISION_VALUES: set[ShipmentTrackingPrecision] = {
    "none",
    "precise",
}


def check_shipment_tracking_precision(value: str) -> ShipmentTrackingPrecision:
    if value in SHIPMENT_TRACKING_PRECISION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentTrackingPrecision, value)
