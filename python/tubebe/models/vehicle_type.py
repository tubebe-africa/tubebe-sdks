# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

VehicleType = Literal[
    "car",
    "motorbike",
    "pickup",
    "reefer",
    "truck_10t_plus",
    "truck_3t",
    "truck_7t",
    "van",
]

VEHICLE_TYPE_VALUES: set[VehicleType] = {
    "car",
    "motorbike",
    "pickup",
    "reefer",
    "truck_10t_plus",
    "truck_3t",
    "truck_7t",
    "van",
}


def check_vehicle_type(value: str) -> VehicleType:
    if value in VEHICLE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(VehicleType, value)
