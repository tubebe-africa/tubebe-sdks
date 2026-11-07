# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrganizationMembershipVerificationStatus = Literal[
    "pending", "restricted", "revoked", "suspended", "unverified", "verified"
]

ORGANIZATION_MEMBERSHIP_VERIFICATION_STATUS_VALUES: set[
    OrganizationMembershipVerificationStatus
] = {
    "pending",
    "restricted",
    "revoked",
    "suspended",
    "unverified",
    "verified",
}


def check_organization_membership_verification_status(
    value: str,
) -> OrganizationMembershipVerificationStatus:
    if value in ORGANIZATION_MEMBERSHIP_VERIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrganizationMembershipVerificationStatus, value)
