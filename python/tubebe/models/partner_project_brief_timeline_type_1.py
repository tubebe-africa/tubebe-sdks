# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProjectBriefTimelineType1 = Literal[
    "not_fixed", "one_to_three_months", "three_to_six_months", "within_a_month"
]

PARTNER_PROJECT_BRIEF_TIMELINE_TYPE_1_VALUES: set[PartnerProjectBriefTimelineType1] = {
    "not_fixed",
    "one_to_three_months",
    "three_to_six_months",
    "within_a_month",
}


def check_partner_project_brief_timeline_type_1(
    value: str,
) -> PartnerProjectBriefTimelineType1:
    if value in PARTNER_PROJECT_BRIEF_TIMELINE_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProjectBriefTimelineType1, value)
