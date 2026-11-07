# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TemperatureProfileInputStatus = Literal["active", "retired"]

TEMPERATURE_PROFILE_INPUT_STATUS_VALUES: set[TemperatureProfileInputStatus] = {
    "active",
    "retired",
}


def check_temperature_profile_input_status(value: str) -> TemperatureProfileInputStatus:
    if value in TEMPERATURE_PROFILE_INPUT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TemperatureProfileInputStatus, value)
