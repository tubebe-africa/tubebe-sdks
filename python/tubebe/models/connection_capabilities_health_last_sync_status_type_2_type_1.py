# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCapabilitiesHealthLastSyncStatusType2Type1 = Literal[
    "failed", "partial", "succeeded"
]

CONNECTION_CAPABILITIES_HEALTH_LAST_SYNC_STATUS_TYPE_2_TYPE_1_VALUES: set[
    ConnectionCapabilitiesHealthLastSyncStatusType2Type1
] = {
    "failed",
    "partial",
    "succeeded",
}


def check_connection_capabilities_health_last_sync_status_type_2_type_1(
    value: str,
) -> ConnectionCapabilitiesHealthLastSyncStatusType2Type1:
    if value in CONNECTION_CAPABILITIES_HEALTH_LAST_SYNC_STATUS_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCapabilitiesHealthLastSyncStatusType2Type1, value)
