# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerSecuritySelfAssessmentSupportHours = Literal[
    "business_hours", "extended_hours", "none", "round_the_clock"
]

PARTNER_SECURITY_SELF_ASSESSMENT_SUPPORT_HOURS_VALUES: set[
    PartnerSecuritySelfAssessmentSupportHours
] = {
    "business_hours",
    "extended_hours",
    "none",
    "round_the_clock",
}


def check_partner_security_self_assessment_support_hours(
    value: str,
) -> PartnerSecuritySelfAssessmentSupportHours:
    if value in PARTNER_SECURITY_SELF_ASSESSMENT_SUPPORT_HOURS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerSecuritySelfAssessmentSupportHours, value)
