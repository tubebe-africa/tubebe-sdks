# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceInputStatus = Literal["active", "retired"]

DEVICE_INPUT_STATUS_VALUES: set[DeviceInputStatus] = {
    "active",
    "retired",
}


def check_device_input_status(value: str) -> DeviceInputStatus:
    if value in DEVICE_INPUT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceInputStatus, value)
