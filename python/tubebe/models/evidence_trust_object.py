# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceTrustObject = Literal["evidence_trust"]

EVIDENCE_TRUST_OBJECT_VALUES: set[EvidenceTrustObject] = {
    "evidence_trust",
}


def check_evidence_trust_object(value: str) -> EvidenceTrustObject:
    if value in EVIDENCE_TRUST_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceTrustObject, value)
