# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OriginInputKind = Literal[
    "collection_centre", "outgrower", "outgrower_group", "own_farm"
]

ORIGIN_INPUT_KIND_VALUES: set[OriginInputKind] = {
    "collection_centre",
    "outgrower",
    "outgrower_group",
    "own_farm",
}


def check_origin_input_kind(value: str) -> OriginInputKind:
    if value in ORIGIN_INPUT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OriginInputKind, value)
