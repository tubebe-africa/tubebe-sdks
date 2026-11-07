# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallCreateReason = Literal[
    "falsified", "labelling", "other", "quality_defect", "regulatory_order", "safety"
]

RECALL_CREATE_REASON_VALUES: set[RecallCreateReason] = {
    "falsified",
    "labelling",
    "other",
    "quality_defect",
    "regulatory_order",
    "safety",
}


def check_recall_create_reason(value: str) -> RecallCreateReason:
    if value in RECALL_CREATE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallCreateReason, value)
