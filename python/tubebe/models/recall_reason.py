# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallReason = Literal[
    "falsified", "labelling", "other", "quality_defect", "regulatory_order", "safety"
]

RECALL_REASON_VALUES: set[RecallReason] = {
    "falsified",
    "labelling",
    "other",
    "quality_defect",
    "regulatory_order",
    "safety",
}


def check_recall_reason(value: str) -> RecallReason:
    if value in RECALL_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallReason, value)
