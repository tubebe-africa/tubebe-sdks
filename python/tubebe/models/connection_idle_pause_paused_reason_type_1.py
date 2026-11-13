# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionIdlePausePausedReasonType1 = Literal["idle", "owner"]

CONNECTION_IDLE_PAUSE_PAUSED_REASON_TYPE_1_VALUES: set[
    ConnectionIdlePausePausedReasonType1
] = {
    "idle",
    "owner",
}


def check_connection_idle_pause_paused_reason_type_1(
    value: str,
) -> ConnectionIdlePausePausedReasonType1:
    if value in CONNECTION_IDLE_PAUSE_PAUSED_REASON_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionIdlePausePausedReasonType1, value)
