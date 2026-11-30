# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceVerificationState = Literal[
    "confirmed",
    "not_anchored",
    "pending",
    "proof_invalid",
    "revoked_access",
    "source_untrusted",
    "unknown_key",
]

EVIDENCE_VERIFICATION_STATE_VALUES: set[EvidenceVerificationState] = {
    "confirmed",
    "not_anchored",
    "pending",
    "proof_invalid",
    "revoked_access",
    "source_untrusted",
    "unknown_key",
}


def check_evidence_verification_state(value: str) -> EvidenceVerificationState:
    if value in EVIDENCE_VERIFICATION_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceVerificationState, value)
