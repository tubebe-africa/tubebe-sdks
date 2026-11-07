# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListRecallsStatus = Literal["active", "withdrawn"]

LIST_RECALLS_STATUS_VALUES: set[ListRecallsStatus] = {
    "active",
    "withdrawn",
}


def check_list_recalls_status(value: str) -> ListRecallsStatus:
    if value in LIST_RECALLS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListRecallsStatus, value)
