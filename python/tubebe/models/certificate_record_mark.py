# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateRecordMark = Literal["built_on_tubebe"]

CERTIFICATE_RECORD_MARK_VALUES: set[CertificateRecordMark] = {
    "built_on_tubebe",
}


def check_certificate_record_mark(value: str) -> CertificateRecordMark:
    if value in CERTIFICATE_RECORD_MARK_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateRecordMark, value)
