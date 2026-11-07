# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsentGrantCoverage = Literal["all", "counterparty", "trades"]

CONSENT_GRANT_COVERAGE_VALUES: set[ConsentGrantCoverage] = {
    "all",
    "counterparty",
    "trades",
}


def check_consent_grant_coverage(value: str) -> ConsentGrantCoverage:
    if value in CONSENT_GRANT_COVERAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsentGrantCoverage, value)
