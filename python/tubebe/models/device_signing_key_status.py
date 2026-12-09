# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceSigningKeyStatus = Literal["active", "expired", "pending", "revoked"]

DEVICE_SIGNING_KEY_STATUS_VALUES: set[DeviceSigningKeyStatus] = {
    "active",
    "expired",
    "pending",
    "revoked",
}


def check_device_signing_key_status(value: str) -> DeviceSigningKeyStatus:
    if value in DEVICE_SIGNING_KEY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceSigningKeyStatus, value)
