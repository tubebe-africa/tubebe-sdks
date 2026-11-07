# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ComplianceCredentialValidity = Literal["expired", "expiring", "valid", "withdrawn"]

COMPLIANCE_CREDENTIAL_VALIDITY_VALUES: set[ComplianceCredentialValidity] = {
    "expired",
    "expiring",
    "valid",
    "withdrawn",
}


def check_compliance_credential_validity(value: str) -> ComplianceCredentialValidity:
    if value in COMPLIANCE_CREDENTIAL_VALIDITY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ComplianceCredentialValidity, value)
