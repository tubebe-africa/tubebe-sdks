# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceabilityProfileInputSectorsItem = Literal[
    "coffee", "flowers", "fresh_produce", "nuts", "other", "processed_food", "tea"
]

TRACEABILITY_PROFILE_INPUT_SECTORS_ITEM_VALUES: set[
    TraceabilityProfileInputSectorsItem
] = {
    "coffee",
    "flowers",
    "fresh_produce",
    "nuts",
    "other",
    "processed_food",
    "tea",
}


def check_traceability_profile_input_sectors_item(
    value: str,
) -> TraceabilityProfileInputSectorsItem:
    if value in TRACEABILITY_PROFILE_INPUT_SECTORS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceabilityProfileInputSectorsItem, value)
