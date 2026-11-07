# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificationEvidenceContentType = Literal["application/json", "application/pdf"]

CERTIFICATION_EVIDENCE_CONTENT_TYPE_VALUES: set[CertificationEvidenceContentType] = {
    "application/json",
    "application/pdf",
}


def check_certification_evidence_content_type(
    value: str,
) -> CertificationEvidenceContentType:
    if value in CERTIFICATION_EVIDENCE_CONTENT_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificationEvidenceContentType, value)
