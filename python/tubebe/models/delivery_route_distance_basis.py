# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryRouteDistanceBasis = Literal["road", "straight_line"]

DELIVERY_ROUTE_DISTANCE_BASIS_VALUES: set[DeliveryRouteDistanceBasis] = {
    "road",
    "straight_line",
}


def check_delivery_route_distance_basis(value: str) -> DeliveryRouteDistanceBasis:
    if value in DELIVERY_ROUTE_DISTANCE_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryRouteDistanceBasis, value)
