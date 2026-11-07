# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceKind = Literal[
    "bluetooth_logger", "gateway", "iot_logger", "manual_probe", "usb_logger"
]

DEVICE_KIND_VALUES: set[DeviceKind] = {
    "bluetooth_logger",
    "gateway",
    "iot_logger",
    "manual_probe",
    "usb_logger",
}


def check_device_kind(value: str) -> DeviceKind:
    if value in DEVICE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceKind, value)
