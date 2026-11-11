# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionUsageConnectionsItemStatus = Literal["active", "disabled", "paused"]

CONNECTION_USAGE_CONNECTIONS_ITEM_STATUS_VALUES: set[
    ConnectionUsageConnectionsItemStatus
] = {
    "active",
    "disabled",
    "paused",
}


def check_connection_usage_connections_item_status(
    value: str,
) -> ConnectionUsageConnectionsItemStatus:
    if value in CONNECTION_USAGE_CONNECTIONS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionUsageConnectionsItemStatus, value)
