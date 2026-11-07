# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListConnectionsStatus = Literal["active", "disabled", "paused"]

LIST_CONNECTIONS_STATUS_VALUES: set[ListConnectionsStatus] = {
    "active",
    "disabled",
    "paused",
}


def check_list_connections_status(value: str) -> ListConnectionsStatus:
    if value in LIST_CONNECTIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListConnectionsStatus, value)
