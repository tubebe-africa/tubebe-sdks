# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceIntegrityEventStatus = Literal["open", "resolved"]

DEVICE_INTEGRITY_EVENT_STATUS_VALUES: set[DeviceIntegrityEventStatus] = {
    "open",
    "resolved",
}


def check_device_integrity_event_status(value: str) -> DeviceIntegrityEventStatus:
    if value in DEVICE_INTEGRITY_EVENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceIntegrityEventStatus, value)
