# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateRecordStatus = Literal[
    "certified", "expired", "revoked", "superseded", "suspended"
]

CERTIFICATE_RECORD_STATUS_VALUES: set[CertificateRecordStatus] = {
    "certified",
    "expired",
    "revoked",
    "superseded",
    "suspended",
}


def check_certificate_record_status(value: str) -> CertificateRecordStatus:
    if value in CERTIFICATE_RECORD_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateRecordStatus, value)
