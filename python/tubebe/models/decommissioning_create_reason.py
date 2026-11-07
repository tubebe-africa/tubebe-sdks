# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DecommissioningCreateReason = Literal[
    "damaged", "destroyed", "exported", "other", "sample", "stolen"
]

DECOMMISSIONING_CREATE_REASON_VALUES: set[DecommissioningCreateReason] = {
    "damaged",
    "destroyed",
    "exported",
    "other",
    "sample",
    "stolen",
}


def check_decommissioning_create_reason(value: str) -> DecommissioningCreateReason:
    if value in DECOMMISSIONING_CREATE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DecommissioningCreateReason, value)
