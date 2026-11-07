# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LotGenealogyDirection = Literal["downstream", "upstream"]

LOT_GENEALOGY_DIRECTION_VALUES: set[LotGenealogyDirection] = {
    "downstream",
    "upstream",
}


def check_lot_genealogy_direction(value: str) -> LotGenealogyDirection:
    if value in LOT_GENEALOGY_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LotGenealogyDirection, value)
