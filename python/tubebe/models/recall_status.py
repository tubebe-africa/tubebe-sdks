# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallStatus = Literal["active", "withdrawn"]

RECALL_STATUS_VALUES: set[RecallStatus] = {
    "active",
    "withdrawn",
}


def check_recall_status(value: str) -> RecallStatus:
    if value in RECALL_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallStatus, value)
