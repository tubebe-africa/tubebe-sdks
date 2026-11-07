# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedUnder2PositionPrecision = Literal["coarse", "none"]

SHARED_UNDER_2_POSITION_PRECISION_VALUES: set[SharedUnder2PositionPrecision] = {
    "coarse",
    "none",
}


def check_shared_under_2_position_precision(
    value: str,
) -> SharedUnder2PositionPrecision:
    if value in SHARED_UNDER_2_POSITION_PRECISION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedUnder2PositionPrecision, value)
