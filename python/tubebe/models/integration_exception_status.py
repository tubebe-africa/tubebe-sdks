# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationExceptionStatus = Literal["ignored", "open", "resolved", "retrying"]

INTEGRATION_EXCEPTION_STATUS_VALUES: set[IntegrationExceptionStatus] = {
    "ignored",
    "open",
    "resolved",
    "retrying",
}


def check_integration_exception_status(value: str) -> IntegrationExceptionStatus:
    if value in INTEGRATION_EXCEPTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationExceptionStatus, value)
