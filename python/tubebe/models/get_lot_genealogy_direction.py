# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

GetLotGenealogyDirection = Literal["downstream", "upstream"]

GET_LOT_GENEALOGY_DIRECTION_VALUES: set[GetLotGenealogyDirection] = {
    "downstream",
    "upstream",
}


def check_get_lot_genealogy_direction(value: str) -> GetLotGenealogyDirection:
    if value in GET_LOT_GENEALOGY_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(GetLotGenealogyDirection, value)
