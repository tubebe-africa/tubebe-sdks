# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StaffAccessEventStaffRolesItem = Literal["ops.network", "ops.partners"]

STAFF_ACCESS_EVENT_STAFF_ROLES_ITEM_VALUES: set[StaffAccessEventStaffRolesItem] = {
    "ops.network",
    "ops.partners",
}


def check_staff_access_event_staff_roles_item(
    value: str,
) -> StaffAccessEventStaffRolesItem:
    if value in STAFF_ACCESS_EVENT_STAFF_ROLES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StaffAccessEventStaffRolesItem, value)
