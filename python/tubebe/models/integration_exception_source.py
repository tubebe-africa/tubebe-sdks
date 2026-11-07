# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionSource = Literal["connection", "source_system", "tubebe"]

INTEGRATION_EXCEPTION_SOURCE_VALUES: set[IntegrationExceptionSource] = {
    "connection",
    "source_system",
    "tubebe",
}


def check_integration_exception_source(value: str) -> IntegrationExceptionSource:
    if value in INTEGRATION_EXCEPTION_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionSource, value)
