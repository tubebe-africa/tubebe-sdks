# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentStatus = Literal[
    "arrived", "cancelled", "closed", "draft", "in_transit", "ready"
]

CONSIGNMENT_STATUS_VALUES: set[ConsignmentStatus] = {
    "arrived",
    "cancelled",
    "closed",
    "draft",
    "in_transit",
    "ready",
}


def check_consignment_status(value: str) -> ConsignmentStatus:
    if value in CONSIGNMENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentStatus, value)
