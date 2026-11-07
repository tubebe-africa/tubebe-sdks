# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateStatus = Literal[
    "certified",
    "expired",
    "pending_review",
    "rejected",
    "revoked",
    "superseded",
    "suspended",
]

CERTIFICATE_STATUS_VALUES: set[CertificateStatus] = {
    "certified",
    "expired",
    "pending_review",
    "rejected",
    "revoked",
    "superseded",
    "suspended",
}


def check_certificate_status(value: str) -> CertificateStatus:
    if value in CERTIFICATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateStatus, value)
