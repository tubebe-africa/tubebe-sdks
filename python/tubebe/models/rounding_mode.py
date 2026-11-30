# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RoundingMode = Literal["half_away_from_zero", "up"]

ROUNDING_MODE_VALUES: set[RoundingMode] = {
    "half_away_from_zero",
    "up",
}


def check_rounding_mode(value: str) -> RoundingMode:
    if value in ROUNDING_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RoundingMode, value)
