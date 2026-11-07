# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificationRunSource = Literal["harness", "manual"]

CERTIFICATION_RUN_SOURCE_VALUES: set[CertificationRunSource] = {
    "harness",
    "manual",
}


def check_certification_run_source(value: str) -> CertificationRunSource:
    if value in CERTIFICATION_RUN_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificationRunSource, value)
