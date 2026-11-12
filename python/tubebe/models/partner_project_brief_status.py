# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProjectBriefStatus = Literal["accepted", "declined", "sent"]

PARTNER_PROJECT_BRIEF_STATUS_VALUES: set[PartnerProjectBriefStatus] = {
    "accepted",
    "declined",
    "sent",
}


def check_partner_project_brief_status(value: str) -> PartnerProjectBriefStatus:
    if value in PARTNER_PROJECT_BRIEF_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProjectBriefStatus, value)
