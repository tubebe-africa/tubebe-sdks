# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StaffAccessEventDataClass = Literal["C3", "C4"]

STAFF_ACCESS_EVENT_DATA_CLASS_VALUES: set[StaffAccessEventDataClass] = {
    "C3",
    "C4",
}


def check_staff_access_event_data_class(value: str) -> StaffAccessEventDataClass:
    if value in STAFF_ACCESS_EVENT_DATA_CLASS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StaffAccessEventDataClass, value)
