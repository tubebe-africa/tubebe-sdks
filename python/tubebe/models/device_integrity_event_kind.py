# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeviceIntegrityEventKind = Literal[
    "calibration_overdue",
    "invalid_signature",
    "sequence_gap",
    "sequence_reset",
    "signature_required",
    "signing_key_expired",
]

DEVICE_INTEGRITY_EVENT_KIND_VALUES: set[DeviceIntegrityEventKind] = {
    "calibration_overdue",
    "invalid_signature",
    "sequence_gap",
    "sequence_reset",
    "signature_required",
    "signing_key_expired",
}


def check_device_integrity_event_kind(value: str) -> DeviceIntegrityEventKind:
    if value in DEVICE_INTEGRITY_EVENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeviceIntegrityEventKind, value)
