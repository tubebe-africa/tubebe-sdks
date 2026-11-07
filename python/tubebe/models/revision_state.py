# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RevisionState = Literal[
    "approved",
    "changes_requested",
    "discarded",
    "draft",
    "rejected",
    "screening",
    "submitted",
    "superseded",
    "withdrawn",
]

REVISION_STATE_VALUES: set[RevisionState] = {
    "approved",
    "changes_requested",
    "discarded",
    "draft",
    "rejected",
    "screening",
    "submitted",
    "superseded",
    "withdrawn",
}


def check_revision_state(value: str) -> RevisionState:
    if value in REVISION_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RevisionState, value)
