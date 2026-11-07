# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionDirection = Literal["inbound", "outbound"]

INTEGRATION_EXCEPTION_DIRECTION_VALUES: set[IntegrationExceptionDirection] = {
    "inbound",
    "outbound",
}


def check_integration_exception_direction(value: str) -> IntegrationExceptionDirection:
    if value in INTEGRATION_EXCEPTION_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionDirection, value)
