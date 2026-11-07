# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerSoftwareCapabilitiesProductCategoriesItem = Literal[
    "ai", "crm", "ecommerce", "erp", "oms", "other", "pos", "tms", "wms", "yms"
]

PARTNER_SOFTWARE_CAPABILITIES_PRODUCT_CATEGORIES_ITEM_VALUES: set[
    PartnerSoftwareCapabilitiesProductCategoriesItem
] = {
    "ai",
    "crm",
    "ecommerce",
    "erp",
    "oms",
    "other",
    "pos",
    "tms",
    "wms",
    "yms",
}


def check_partner_software_capabilities_product_categories_item(
    value: str,
) -> PartnerSoftwareCapabilitiesProductCategoriesItem:
    if value in PARTNER_SOFTWARE_CAPABILITIES_PRODUCT_CATEGORIES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerSoftwareCapabilitiesProductCategoriesItem, value)
