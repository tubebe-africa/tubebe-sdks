# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

AggregationCreateAction = Literal["add", "delete"]

AGGREGATION_CREATE_ACTION_VALUES: set[AggregationCreateAction] = {
    "add",
    "delete",
}


def check_aggregation_create_action(value: str) -> AggregationCreateAction:
    if value in AGGREGATION_CREATE_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(AggregationCreateAction, value)
