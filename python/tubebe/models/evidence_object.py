# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceObject = Literal["evidence"]

EVIDENCE_OBJECT_VALUES: set[EvidenceObject] = {
    "evidence",
}


def check_evidence_object(value: str) -> EvidenceObject:
    if value in EVIDENCE_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceObject, value)
