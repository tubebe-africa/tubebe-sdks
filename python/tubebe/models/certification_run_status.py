# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificationRunStatus = Literal[
    "cancelled", "consumed", "errored", "expired", "failed", "passed", "queued"
]

CERTIFICATION_RUN_STATUS_VALUES: set[CertificationRunStatus] = {
    "cancelled",
    "consumed",
    "errored",
    "expired",
    "failed",
    "passed",
    "queued",
}


def check_certification_run_status(value: str) -> CertificationRunStatus:
    if value in CERTIFICATION_RUN_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificationRunStatus, value)
