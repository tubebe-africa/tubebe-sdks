# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationCreateKind = Literal[
    "depot", "factory", "farm", "office", "other", "port", "store", "warehouse"
]

LOCATION_CREATE_KIND_VALUES: set[LocationCreateKind] = {
    "depot",
    "factory",
    "farm",
    "office",
    "other",
    "port",
    "store",
    "warehouse",
}


def check_location_create_kind(value: str) -> LocationCreateKind:
    if value in LOCATION_CREATE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationCreateKind, value)
