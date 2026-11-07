# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceCalibrationStatus = Literal["due_soon", "overdue", "unknown", "valid"]

DEVICE_CALIBRATION_STATUS_VALUES: set[DeviceCalibrationStatus] = {
    "due_soon",
    "overdue",
    "unknown",
    "valid",
}


def check_device_calibration_status(value: str) -> DeviceCalibrationStatus:
    if value in DEVICE_CALIBRATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceCalibrationStatus, value)
