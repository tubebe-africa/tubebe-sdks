# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RoundingIncrement = Literal["0.01", "1", "10", "100", "5", "50"]

ROUNDING_INCREMENT_VALUES: set[RoundingIncrement] = {
    "0.01",
    "1",
    "10",
    "100",
    "5",
    "50",
}


def check_rounding_increment(value: str) -> RoundingIncrement:
    if value in ROUNDING_INCREMENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RoundingIncrement, value)
