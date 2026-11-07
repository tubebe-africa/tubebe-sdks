# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TemperatureProfileInputBasis = Literal["buyer_specification", "own", "template"]

TEMPERATURE_PROFILE_INPUT_BASIS_VALUES: set[TemperatureProfileInputBasis] = {
    "buyer_specification",
    "own",
    "template",
}


def check_temperature_profile_input_basis(value: str) -> TemperatureProfileInputBasis:
    if value in TEMPERATURE_PROFILE_INPUT_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TemperatureProfileInputBasis, value)
