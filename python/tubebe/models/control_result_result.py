# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ControlResultResult = Literal["fail", "not_applicable", "pass"]

CONTROL_RESULT_RESULT_VALUES: set[ControlResultResult] = {
    "fail",
    "not_applicable",
    "pass",
}


def check_control_result_result(value: str) -> ControlResultResult:
    if value in CONTROL_RESULT_RESULT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ControlResultResult, value)
