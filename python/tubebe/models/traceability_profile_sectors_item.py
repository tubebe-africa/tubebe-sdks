# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceabilityProfileSectorsItem = Literal[
    "coffee", "flowers", "fresh_produce", "nuts", "other", "processed_food", "tea"
]

TRACEABILITY_PROFILE_SECTORS_ITEM_VALUES: set[TraceabilityProfileSectorsItem] = {
    "coffee",
    "flowers",
    "fresh_produce",
    "nuts",
    "other",
    "processed_food",
    "tea",
}


def check_traceability_profile_sectors_item(
    value: str,
) -> TraceabilityProfileSectorsItem:
    if value in TRACEABILITY_PROFILE_SECTORS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceabilityProfileSectorsItem, value)
