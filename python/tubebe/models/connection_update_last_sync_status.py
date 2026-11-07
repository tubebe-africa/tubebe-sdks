# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionUpdateLastSyncStatus = Literal["failed", "partial", "succeeded"]

CONNECTION_UPDATE_LAST_SYNC_STATUS_VALUES: set[ConnectionUpdateLastSyncStatus] = {
    "failed",
    "partial",
    "succeeded",
}


def check_connection_update_last_sync_status(
    value: str,
) -> ConnectionUpdateLastSyncStatus:
    if value in CONNECTION_UPDATE_LAST_SYNC_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionUpdateLastSyncStatus, value)
