# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedGrantCoverage = Literal["all", "counterparty", "trades"]

SHARED_GRANT_COVERAGE_VALUES: set[SharedGrantCoverage] = {
    "all",
    "counterparty",
    "trades",
}


def check_shared_grant_coverage(value: str) -> SharedGrantCoverage:
    if value in SHARED_GRANT_COVERAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedGrantCoverage, value)
