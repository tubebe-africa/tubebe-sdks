# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionProbationLimitSource = Literal["default", "tubebe_staff"]

CONNECTION_PROBATION_LIMIT_SOURCE_VALUES: set[ConnectionProbationLimitSource] = {
    "default",
    "tubebe_staff",
}


def check_connection_probation_limit_source(
    value: str,
) -> ConnectionProbationLimitSource:
    if value in CONNECTION_PROBATION_LIMIT_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionProbationLimitSource, value)
