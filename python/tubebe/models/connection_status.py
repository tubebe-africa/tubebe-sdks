# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionStatus = Literal["active", "disabled", "paused"]

CONNECTION_STATUS_VALUES: set[ConnectionStatus] = {
    "active",
    "disabled",
    "paused",
}


def check_connection_status(value: str) -> ConnectionStatus:
    if value in CONNECTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionStatus, value)
