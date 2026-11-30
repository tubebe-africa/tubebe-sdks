# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceAnchoring = Literal[
    "confirmed", "not_anchored", "pending", "revoked_access", "superseded"
]

EVIDENCE_ANCHORING_VALUES: set[EvidenceAnchoring] = {
    "confirmed",
    "not_anchored",
    "pending",
    "revoked_access",
    "superseded",
}


def check_evidence_anchoring(value: str) -> EvidenceAnchoring:
    if value in EVIDENCE_ANCHORING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceAnchoring, value)
