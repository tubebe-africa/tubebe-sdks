# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerHardwareCapabilitiesIntegrationOptionsItem = Literal[
    "api", "drivers", "none", "sdk"
]

PARTNER_HARDWARE_CAPABILITIES_INTEGRATION_OPTIONS_ITEM_VALUES: set[
    PartnerHardwareCapabilitiesIntegrationOptionsItem
] = {
    "api",
    "drivers",
    "none",
    "sdk",
}


def check_partner_hardware_capabilities_integration_options_item(
    value: str,
) -> PartnerHardwareCapabilitiesIntegrationOptionsItem:
    if value in PARTNER_HARDWARE_CAPABILITIES_INTEGRATION_OPTIONS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerHardwareCapabilitiesIntegrationOptionsItem, value)
