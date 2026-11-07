# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListPeopleStatus = Literal["active", "removed"]

LIST_PEOPLE_STATUS_VALUES: set[ListPeopleStatus] = {
    "active",
    "removed",
}


def check_list_people_status(value: str) -> ListPeopleStatus:
    if value in LIST_PEOPLE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListPeopleStatus, value)
