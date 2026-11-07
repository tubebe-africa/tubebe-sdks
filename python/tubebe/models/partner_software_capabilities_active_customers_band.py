# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerSoftwareCapabilitiesActiveCustomersBand = Literal[
    "1001_plus", "11_50", "1_10", "201_1000", "51_200", "none"
]

PARTNER_SOFTWARE_CAPABILITIES_ACTIVE_CUSTOMERS_BAND_VALUES: set[
    PartnerSoftwareCapabilitiesActiveCustomersBand
] = {
    "1001_plus",
    "11_50",
    "1_10",
    "201_1000",
    "51_200",
    "none",
}


def check_partner_software_capabilities_active_customers_band(
    value: str,
) -> PartnerSoftwareCapabilitiesActiveCustomersBand:
    if value in PARTNER_SOFTWARE_CAPABILITIES_ACTIVE_CUSTOMERS_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerSoftwareCapabilitiesActiveCustomersBand, value)
