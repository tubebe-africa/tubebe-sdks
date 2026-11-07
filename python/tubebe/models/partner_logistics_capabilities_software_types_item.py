# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerLogisticsCapabilitiesSoftwareTypesItem = Literal[
    "dispatch", "last_mile", "other", "tms", "warehousing"
]

PARTNER_LOGISTICS_CAPABILITIES_SOFTWARE_TYPES_ITEM_VALUES: set[
    PartnerLogisticsCapabilitiesSoftwareTypesItem
] = {
    "dispatch",
    "last_mile",
    "other",
    "tms",
    "warehousing",
}


def check_partner_logistics_capabilities_software_types_item(
    value: str,
) -> PartnerLogisticsCapabilitiesSoftwareTypesItem:
    if value in PARTNER_LOGISTICS_CAPABILITIES_SOFTWARE_TYPES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerLogisticsCapabilitiesSoftwareTypesItem, value)
