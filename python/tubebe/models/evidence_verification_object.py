# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceVerificationObject = Literal["evidence_verification"]

EVIDENCE_VERIFICATION_OBJECT_VALUES: set[EvidenceVerificationObject] = {
    "evidence_verification",
}


def check_evidence_verification_object(value: str) -> EvidenceVerificationObject:
    if value in EVIDENCE_VERIFICATION_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceVerificationObject, value)
