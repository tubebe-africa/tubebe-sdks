# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerFinanceCapabilitiesProductTypesItem = Literal[
    "cargo_insurance",
    "credit_insurance",
    "inventory_finance",
    "invoice_finance",
    "other",
    "po_finance",
    "trade_finance",
]

PARTNER_FINANCE_CAPABILITIES_PRODUCT_TYPES_ITEM_VALUES: set[
    PartnerFinanceCapabilitiesProductTypesItem
] = {
    "cargo_insurance",
    "credit_insurance",
    "inventory_finance",
    "invoice_finance",
    "other",
    "po_finance",
    "trade_finance",
}


def check_partner_finance_capabilities_product_types_item(
    value: str,
) -> PartnerFinanceCapabilitiesProductTypesItem:
    if value in PARTNER_FINANCE_CAPABILITIES_PRODUCT_TYPES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerFinanceCapabilitiesProductTypesItem, value)
