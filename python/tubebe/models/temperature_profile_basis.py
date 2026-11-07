# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TemperatureProfileBasis = Literal["buyer_specification", "own", "template"]

TEMPERATURE_PROFILE_BASIS_VALUES: set[TemperatureProfileBasis] = {
    "buyer_specification",
    "own",
    "template",
}


def check_temperature_profile_basis(value: str) -> TemperatureProfileBasis:
    if value in TEMPERATURE_PROFILE_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TemperatureProfileBasis, value)
