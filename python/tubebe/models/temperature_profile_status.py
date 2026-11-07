# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TemperatureProfileStatus = Literal["active", "retired"]

TEMPERATURE_PROFILE_STATUS_VALUES: set[TemperatureProfileStatus] = {
    "active",
    "retired",
}


def check_temperature_profile_status(value: str) -> TemperatureProfileStatus:
    if value in TEMPERATURE_PROFILE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TemperatureProfileStatus, value)
