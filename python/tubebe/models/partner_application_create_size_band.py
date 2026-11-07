# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateSizeBand = Literal[
    "1001_plus", "11_50", "1_10", "251_1000", "51_250"
]

PARTNER_APPLICATION_CREATE_SIZE_BAND_VALUES: set[PartnerApplicationCreateSizeBand] = {
    "1001_plus",
    "11_50",
    "1_10",
    "251_1000",
    "51_250",
}


def check_partner_application_create_size_band(
    value: str,
) -> PartnerApplicationCreateSizeBand:
    if value in PARTNER_APPLICATION_CREATE_SIZE_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateSizeBand, value)
