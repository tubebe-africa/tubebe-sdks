# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerIntegrationCapabilitiesImplementationCapacityBand = Literal[
    "11_plus", "1_2", "3_5", "6_10"
]

PARTNER_INTEGRATION_CAPABILITIES_IMPLEMENTATION_CAPACITY_BAND_VALUES: set[
    PartnerIntegrationCapabilitiesImplementationCapacityBand
] = {
    "11_plus",
    "1_2",
    "3_5",
    "6_10",
}


def check_partner_integration_capabilities_implementation_capacity_band(
    value: str,
) -> PartnerIntegrationCapabilitiesImplementationCapacityBand:
    if value in PARTNER_INTEGRATION_CAPABILITIES_IMPLEMENTATION_CAPACITY_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerIntegrationCapabilitiesImplementationCapacityBand, value)
