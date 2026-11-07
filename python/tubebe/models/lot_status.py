# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LotStatus = Literal["active", "closed"]

LOT_STATUS_VALUES: set[LotStatus] = {
    "active",
    "closed",
}


def check_lot_status(value: str) -> LotStatus:
    if value in LOT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LotStatus, value)
