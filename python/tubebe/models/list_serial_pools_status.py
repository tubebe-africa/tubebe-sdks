# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListSerialPoolsStatus = Literal["closed", "open"]

LIST_SERIAL_POOLS_STATUS_VALUES: set[ListSerialPoolsStatus] = {
    "closed",
    "open",
}


def check_list_serial_pools_status(value: str) -> ListSerialPoolsStatus:
    if value in LIST_SERIAL_POOLS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListSerialPoolsStatus, value)
