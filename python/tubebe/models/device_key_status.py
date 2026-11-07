# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceKeyStatus = Literal["active", "revoked"]

DEVICE_KEY_STATUS_VALUES: set[DeviceKeyStatus] = {
    "active",
    "revoked",
}


def check_device_key_status(value: str) -> DeviceKeyStatus:
    if value in DEVICE_KEY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceKeyStatus, value)
