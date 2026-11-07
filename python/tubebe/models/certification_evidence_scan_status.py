# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificationEvidenceScanStatus = Literal[
    "clean", "quarantined", "rejected", "scan_failed", "scanning"
]

CERTIFICATION_EVIDENCE_SCAN_STATUS_VALUES: set[CertificationEvidenceScanStatus] = {
    "clean",
    "quarantined",
    "rejected",
    "scan_failed",
    "scanning",
}


def check_certification_evidence_scan_status(
    value: str,
) -> CertificationEvidenceScanStatus:
    if value in CERTIFICATION_EVIDENCE_SCAN_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificationEvidenceScanStatus, value)
