# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkAssistanceMode = Literal[
    "assisted_connection", "implementation_project", "pilot", "self_service", "unsure"
]

NETWORK_ASSISTANCE_MODE_VALUES: set[NetworkAssistanceMode] = {
    "assisted_connection",
    "implementation_project",
    "pilot",
    "self_service",
    "unsure",
}


def check_network_assistance_mode(value: str) -> NetworkAssistanceMode:
    if value in NETWORK_ASSISTANCE_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkAssistanceMode, value)
