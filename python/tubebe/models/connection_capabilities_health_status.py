# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCapabilitiesHealthStatus = Literal["active", "disabled", "paused"]

CONNECTION_CAPABILITIES_HEALTH_STATUS_VALUES: set[
    ConnectionCapabilitiesHealthStatus
] = {
    "active",
    "disabled",
    "paused",
}


def check_connection_capabilities_health_status(
    value: str,
) -> ConnectionCapabilitiesHealthStatus:
    if value in CONNECTION_CAPABILITIES_HEALTH_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCapabilitiesHealthStatus, value)
