# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CertificationProfile = Literal["buyer", "carrier", "invoicing", "supplier"]

CERTIFICATION_PROFILE_VALUES: set[CertificationProfile] = {
    "buyer",
    "carrier",
    "invoicing",
    "supplier",
}


def check_certification_profile(value: str) -> CertificationProfile:
    if value in CERTIFICATION_PROFILE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CertificationProfile, value)
