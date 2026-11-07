# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateOnboardingCapacityBand = Literal[
    "101_plus", "1_5", "21_100", "6_20"
]

PARTNER_APPLICATION_CREATE_ONBOARDING_CAPACITY_BAND_VALUES: set[
    PartnerApplicationCreateOnboardingCapacityBand
] = {
    "101_plus",
    "1_5",
    "21_100",
    "6_20",
}


def check_partner_application_create_onboarding_capacity_band(
    value: str,
) -> PartnerApplicationCreateOnboardingCapacityBand:
    if value in PARTNER_APPLICATION_CREATE_ONBOARDING_CAPACITY_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateOnboardingCapacityBand, value)
