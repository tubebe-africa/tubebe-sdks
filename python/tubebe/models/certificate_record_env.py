# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificateRecordEnv = Literal["production", "sandbox"]

CERTIFICATE_RECORD_ENV_VALUES: set[CertificateRecordEnv] = {
    "production",
    "sandbox",
}


def check_certificate_record_env(value: str) -> CertificateRecordEnv:
    if value in CERTIFICATE_RECORD_ENV_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificateRecordEnv, value)
