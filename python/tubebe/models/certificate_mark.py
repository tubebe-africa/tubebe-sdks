# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateMark = Literal["built_on_tubebe"]

CERTIFICATE_MARK_VALUES: set[CertificateMark] = {
    "built_on_tubebe",
}


def check_certificate_mark(value: str) -> CertificateMark:
    if value in CERTIFICATE_MARK_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateMark, value)
