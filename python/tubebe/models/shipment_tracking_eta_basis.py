# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentTrackingEtaBasis = Literal["carrier", "road_route", "straight_line"]

SHIPMENT_TRACKING_ETA_BASIS_VALUES: set[ShipmentTrackingEtaBasis] = {
    "carrier",
    "road_route",
    "straight_line",
}


def check_shipment_tracking_eta_basis(value: str) -> ShipmentTrackingEtaBasis:
    if value in SHIPMENT_TRACKING_ETA_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentTrackingEtaBasis, value)
