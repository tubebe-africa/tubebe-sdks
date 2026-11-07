# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListSerialPoolSerialsState = Literal[
    "commissioned", "decommissioned", "issued", "voided"
]

LIST_SERIAL_POOL_SERIALS_STATE_VALUES: set[ListSerialPoolSerialsState] = {
    "commissioned",
    "decommissioned",
    "issued",
    "voided",
}


def check_list_serial_pool_serials_state(value: str) -> ListSerialPoolSerialsState:
    if value in LIST_SERIAL_POOL_SERIALS_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListSerialPoolSerialsState, value)
