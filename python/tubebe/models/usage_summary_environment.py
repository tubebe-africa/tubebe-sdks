# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

UsageSummaryEnvironment = Literal["production", "sandbox"]

USAGE_SUMMARY_ENVIRONMENT_VALUES: set[UsageSummaryEnvironment] = {
    "production",
    "sandbox",
}


def check_usage_summary_environment(value: str) -> UsageSummaryEnvironment:
    if value in USAGE_SUMMARY_ENVIRONMENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(UsageSummaryEnvironment, value)
