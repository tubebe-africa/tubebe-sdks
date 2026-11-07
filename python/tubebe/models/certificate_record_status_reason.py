# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateRecordStatusReason = Literal["licence", "policy", "security"]

CERTIFICATE_RECORD_STATUS_REASON_VALUES: set[CertificateRecordStatusReason] = {
    "licence",
    "policy",
    "security",
}


def check_certificate_record_status_reason(value: str) -> CertificateRecordStatusReason:
    if value in CERTIFICATE_RECORD_STATUS_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateRecordStatusReason, value)
