# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DecommissioningReason = Literal[
    "damaged", "destroyed", "exported", "other", "sample", "stolen"
]

DECOMMISSIONING_REASON_VALUES: set[DecommissioningReason] = {
    "damaged",
    "destroyed",
    "exported",
    "other",
    "sample",
    "stolen",
}


def check_decommissioning_reason(value: str) -> DecommissioningReason:
    if value in DECOMMISSIONING_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DecommissioningReason, value)
