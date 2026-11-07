# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkRequestStatusStatus = Literal[
    "active", "closed", "in_review", "information_requested", "onboarding", "received"
]

NETWORK_REQUEST_STATUS_STATUS_VALUES: set[NetworkRequestStatusStatus] = {
    "active",
    "closed",
    "in_review",
    "information_requested",
    "onboarding",
    "received",
}


def check_network_request_status_status(value: str) -> NetworkRequestStatusStatus:
    if value in NETWORK_REQUEST_STATUS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkRequestStatusStatus, value)
