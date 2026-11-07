# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionUpdateStatus = Literal["active", "paused"]

CONNECTION_UPDATE_STATUS_VALUES: set[ConnectionUpdateStatus] = {
    "active",
    "paused",
}


def check_connection_update_status(value: str) -> ConnectionUpdateStatus:
    if value in CONNECTION_UPDATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionUpdateStatus, value)
