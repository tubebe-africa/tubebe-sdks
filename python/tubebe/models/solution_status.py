# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SolutionStatus = Literal["registered", "retired"]

SOLUTION_STATUS_VALUES: set[SolutionStatus] = {
    "registered",
    "retired",
}


def check_solution_status(value: str) -> SolutionStatus:
    if value in SOLUTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SolutionStatus, value)
