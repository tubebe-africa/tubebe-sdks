# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LotKind = Literal["harvest", "packed", "processed", "received"]

LOT_KIND_VALUES: set[LotKind] = {
    "harvest",
    "packed",
    "processed",
    "received",
}


def check_lot_kind(value: str) -> LotKind:
    if value in LOT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LotKind, value)
