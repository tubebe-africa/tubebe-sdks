# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ComplianceCredentialVerificationStatus = Literal["rejected", "unverified", "verified"]

COMPLIANCE_CREDENTIAL_VERIFICATION_STATUS_VALUES: set[
    ComplianceCredentialVerificationStatus
] = {
    "rejected",
    "unverified",
    "verified",
}


def check_compliance_credential_verification_status(
    value: str,
) -> ComplianceCredentialVerificationStatus:
    if value in COMPLIANCE_CREDENTIAL_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ComplianceCredentialVerificationStatus, value)
