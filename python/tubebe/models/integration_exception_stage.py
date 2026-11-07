# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionStage = Literal[
    "apply", "deliver", "map", "parse", "transport", "validate"
]

INTEGRATION_EXCEPTION_STAGE_VALUES: set[IntegrationExceptionStage] = {
    "apply",
    "deliver",
    "map",
    "parse",
    "transport",
    "validate",
}


def check_integration_exception_stage(value: str) -> IntegrationExceptionStage:
    if value in INTEGRATION_EXCEPTION_STAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionStage, value)
