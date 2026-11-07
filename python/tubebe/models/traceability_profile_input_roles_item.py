# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceabilityProfileInputRolesItem = Literal[
    "aggregator", "exporter", "pack_house", "producer"
]

TRACEABILITY_PROFILE_INPUT_ROLES_ITEM_VALUES: set[TraceabilityProfileInputRolesItem] = {
    "aggregator",
    "exporter",
    "pack_house",
    "producer",
}


def check_traceability_profile_input_roles_item(
    value: str,
) -> TraceabilityProfileInputRolesItem:
    if value in TRACEABILITY_PROFILE_INPUT_ROLES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceabilityProfileInputRolesItem, value)
