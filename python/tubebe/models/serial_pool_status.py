# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SerialPoolStatus = Literal["closed", "open"]

SERIAL_POOL_STATUS_VALUES: set[SerialPoolStatus] = {
    "closed",
    "open",
}


def check_serial_pool_status(value: str) -> SerialPoolStatus:
    if value in SERIAL_POOL_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SerialPoolStatus, value)
