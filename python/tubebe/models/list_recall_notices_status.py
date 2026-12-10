# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListRecallNoticesStatus = Literal["acknowledged", "open", "withdrawn"]

LIST_RECALL_NOTICES_STATUS_VALUES: set[ListRecallNoticesStatus] = {
    "acknowledged",
    "open",
    "withdrawn",
}


def check_list_recall_notices_status(value: str) -> ListRecallNoticesStatus:
    if value in LIST_RECALL_NOTICES_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListRecallNoticesStatus, value)
