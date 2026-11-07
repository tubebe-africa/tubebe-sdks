# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrganizationVerificationStatus = Literal[
    "pending", "restricted", "revoked", "suspended", "unverified", "verified"
]

ORGANIZATION_VERIFICATION_STATUS_VALUES: set[OrganizationVerificationStatus] = {
    "pending",
    "restricted",
    "revoked",
    "suspended",
    "unverified",
    "verified",
}


def check_organization_verification_status(
    value: str,
) -> OrganizationVerificationStatus:
    if value in ORGANIZATION_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrganizationVerificationStatus, value)
