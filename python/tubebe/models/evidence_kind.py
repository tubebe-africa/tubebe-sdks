# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceKind = Literal[
    "harness_report", "other", "penetration_test", "questionnaire", "sbom"
]

EVIDENCE_KIND_VALUES: set[EvidenceKind] = {
    "harness_report",
    "other",
    "penetration_test",
    "questionnaire",
    "sbom",
}


def check_evidence_kind(value: str) -> EvidenceKind:
    if value in EVIDENCE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceKind, value)
