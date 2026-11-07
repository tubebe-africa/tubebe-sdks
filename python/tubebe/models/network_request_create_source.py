# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkRequestCreateSource = Literal[
    "developer_portal", "other", "website", "workspace"
]

NETWORK_REQUEST_CREATE_SOURCE_VALUES: set[NetworkRequestCreateSource] = {
    "developer_portal",
    "other",
    "website",
    "workspace",
}


def check_network_request_create_source(value: str) -> NetworkRequestCreateSource:
    if value in NETWORK_REQUEST_CREATE_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkRequestCreateSource, value)
