# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedPlaceKind = Literal["location", "origin", "port"]

SHARED_PLACE_KIND_VALUES: set[SharedPlaceKind] = {
    "location",
    "origin",
    "port",
}


def check_shared_place_kind(value: str) -> SharedPlaceKind:
    if value in SHARED_PLACE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedPlaceKind, value)
