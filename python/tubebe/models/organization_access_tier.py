# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrganizationAccessTier = Literal["open", "regulated", "verified"]

ORGANIZATION_ACCESS_TIER_VALUES: set[OrganizationAccessTier] = {
    "open",
    "regulated",
    "verified",
}


def check_organization_access_tier(value: str) -> OrganizationAccessTier:
    if value in ORGANIZATION_ACCESS_TIER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrganizationAccessTier, value)
