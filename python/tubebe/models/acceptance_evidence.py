# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

AcceptanceEvidence = Literal[
    "operator_portal_check", "resend_probe", "response", "route_lookup"
]

ACCEPTANCE_EVIDENCE_VALUES: set[AcceptanceEvidence] = {
    "operator_portal_check",
    "resend_probe",
    "response",
    "route_lookup",
}


def check_acceptance_evidence(value: str) -> AcceptanceEvidence:
    if value in ACCEPTANCE_EVIDENCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(AcceptanceEvidence, value)
