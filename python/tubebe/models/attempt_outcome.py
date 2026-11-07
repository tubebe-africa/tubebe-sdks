# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

AttemptOutcome = Literal[
    "absent", "accepted", "not_sent", "pending", "rejected", "unknown"
]

ATTEMPT_OUTCOME_VALUES: set[AttemptOutcome] = {
    "absent",
    "accepted",
    "not_sent",
    "pending",
    "rejected",
    "unknown",
}


def check_attempt_outcome(value: str) -> AttemptOutcome:
    if value in ATTEMPT_OUTCOME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(AttemptOutcome, value)
