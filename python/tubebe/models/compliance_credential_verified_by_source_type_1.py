# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ComplianceCredentialVerifiedBySourceType1 = Literal[
    "afa", "globalgap", "kentrade", "kephis", "nhts"
]

COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_1_VALUES: set[
    ComplianceCredentialVerifiedBySourceType1
] = {
    "afa",
    "globalgap",
    "kentrade",
    "kephis",
    "nhts",
}


def check_compliance_credential_verified_by_source_type_1(
    value: str,
) -> ComplianceCredentialVerifiedBySourceType1:
    if value in COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ComplianceCredentialVerifiedBySourceType1, value)
