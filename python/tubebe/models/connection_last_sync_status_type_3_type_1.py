# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionLastSyncStatusType3Type1 = Literal["failed", "partial", "succeeded"]

CONNECTION_LAST_SYNC_STATUS_TYPE_3_TYPE_1_VALUES: set[
    ConnectionLastSyncStatusType3Type1
] = {
    "failed",
    "partial",
    "succeeded",
}


def check_connection_last_sync_status_type_3_type_1(
    value: str,
) -> ConnectionLastSyncStatusType3Type1:
    if value in CONNECTION_LAST_SYNC_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionLastSyncStatusType3Type1, value)
