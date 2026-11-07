# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ComplianceCredentialVerifiedBySourceType3Type1 = Literal[
    "afa", "globalgap", "kentrade", "kephis", "nhts"
]

COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_3_TYPE_1_VALUES: set[
    ComplianceCredentialVerifiedBySourceType3Type1
] = {
    "afa",
    "globalgap",
    "kentrade",
    "kephis",
    "nhts",
}


def check_compliance_credential_verified_by_source_type_3_type_1(
    value: str,
) -> ComplianceCredentialVerifiedBySourceType3Type1:
    if value in COMPLIANCE_CREDENTIAL_VERIFIED_BY_SOURCE_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ComplianceCredentialVerifiedBySourceType3Type1, value)
