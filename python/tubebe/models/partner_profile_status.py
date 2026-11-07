# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProfileStatus = Literal["active", "suspended", "withdrawn"]

PARTNER_PROFILE_STATUS_VALUES: set[PartnerProfileStatus] = {
    "active",
    "suspended",
    "withdrawn",
}


def check_partner_profile_status(value: str) -> PartnerProfileStatus:
    if value in PARTNER_PROFILE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProfileStatus, value)
