# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProblemErrorSource = Literal["connection", "source_system", "tubebe"]

PROBLEM_ERROR_SOURCE_VALUES: set[ProblemErrorSource] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_problem_error_source(value: str) -> ProblemErrorSource:
    if value in PROBLEM_ERROR_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProblemErrorSource, value)
