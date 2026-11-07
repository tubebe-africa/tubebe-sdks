# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceStatus = Literal["active", "retired"]

DEVICE_STATUS_VALUES: set[DeviceStatus] = {
    "active",
    "retired",
}


def check_device_status(value: str) -> DeviceStatus:
    if value in DEVICE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceStatus, value)
