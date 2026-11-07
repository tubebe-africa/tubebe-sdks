# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApprovalDecisionOutcome = Literal["approved", "rejected"]

APPROVAL_DECISION_OUTCOME_VALUES: set[ApprovalDecisionOutcome] = {
    "approved",
    "rejected",
}


def check_approval_decision_outcome(value: str) -> ApprovalDecisionOutcome:
    if value in APPROVAL_DECISION_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApprovalDecisionOutcome, value)
