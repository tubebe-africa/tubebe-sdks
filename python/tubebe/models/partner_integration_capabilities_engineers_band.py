# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerIntegrationCapabilitiesEngineersBand = Literal[
    "1_5", "201_plus", "21_50", "51_200", "6_20"
]

PARTNER_INTEGRATION_CAPABILITIES_ENGINEERS_BAND_VALUES: set[
    PartnerIntegrationCapabilitiesEngineersBand
] = {
    "1_5",
    "201_plus",
    "21_50",
    "51_200",
    "6_20",
}


def check_partner_integration_capabilities_engineers_band(
    value: str,
) -> PartnerIntegrationCapabilitiesEngineersBand:
    if value in PARTNER_INTEGRATION_CAPABILITIES_ENGINEERS_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerIntegrationCapabilitiesEngineersBand, value)
