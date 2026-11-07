# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateYearsOperatingBand = Literal[
    "1_to_3", "3_to_5", "5_to_10", "less_than_1", "more_than_10"
]

PARTNER_APPLICATION_CREATE_YEARS_OPERATING_BAND_VALUES: set[
    PartnerApplicationCreateYearsOperatingBand
] = {
    "1_to_3",
    "3_to_5",
    "5_to_10",
    "less_than_1",
    "more_than_10",
}


def check_partner_application_create_years_operating_band(
    value: str,
) -> PartnerApplicationCreateYearsOperatingBand:
    if value in PARTNER_APPLICATION_CREATE_YEARS_OPERATING_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateYearsOperatingBand, value)
