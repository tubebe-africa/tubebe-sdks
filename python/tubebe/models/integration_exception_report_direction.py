# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionReportDirection = Literal["inbound", "outbound"]

INTEGRATION_EXCEPTION_REPORT_DIRECTION_VALUES: set[
    IntegrationExceptionReportDirection
] = {
    "inbound",
    "outbound",
}


def check_integration_exception_report_direction(
    value: str,
) -> IntegrationExceptionReportDirection:
    if value in INTEGRATION_EXCEPTION_REPORT_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionReportDirection, value)
