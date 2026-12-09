# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListDeviceIntegrityEventsStatus = Literal["open", "resolved"]

LIST_DEVICE_INTEGRITY_EVENTS_STATUS_VALUES: set[ListDeviceIntegrityEventsStatus] = {
    "open",
    "resolved",
}


def check_list_device_integrity_events_status(
    value: str,
) -> ListDeviceIntegrityEventsStatus:
    if value in LIST_DEVICE_INTEGRITY_EVENTS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListDeviceIntegrityEventsStatus, value)
