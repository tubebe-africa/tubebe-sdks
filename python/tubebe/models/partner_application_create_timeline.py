# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateTimeline = Literal[
    "exploring", "immediately", "within_12_months", "within_3_months", "within_6_months"
]

PARTNER_APPLICATION_CREATE_TIMELINE_VALUES: set[PartnerApplicationCreateTimeline] = {
    "exploring",
    "immediately",
    "within_12_months",
    "within_3_months",
    "within_6_months",
}


def check_partner_application_create_timeline(
    value: str,
) -> PartnerApplicationCreateTimeline:
    if value in PARTNER_APPLICATION_CREATE_TIMELINE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateTimeline, value)
