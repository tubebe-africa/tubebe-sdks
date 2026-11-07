# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ComplianceCredentialVerifiedBySourceType2Type1 = Literal[
    "afa", "globalgap", "kentrade", "kephis", "nhts"
]

COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_2_TYPE_1_VALUES: set[
    ComplianceCredentialVerifiedBySourceType2Type1
] = {
    "afa",
    "globalgap",
    "kentrade",
    "kephis",
    "nhts",
}


def check_compliance_credential_verified_by_source_type_2_type_1(
    value: str,
) -> ComplianceCredentialVerifiedBySourceType2Type1:
    if value in COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ComplianceCredentialVerifiedBySourceType2Type1, value)
