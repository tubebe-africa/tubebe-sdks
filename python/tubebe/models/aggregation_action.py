# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

AggregationAction = Literal["add", "delete"]

AGGREGATION_ACTION_VALUES: set[AggregationAction] = {
    "add",
    "delete",
}


def check_aggregation_action(value: str) -> AggregationAction:
    if value in AGGREGATION_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(AggregationAction, value)
