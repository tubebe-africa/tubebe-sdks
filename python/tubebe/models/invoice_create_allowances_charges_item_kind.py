# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoiceCreateAllowancesChargesItemKind = Literal["allowance", "charge"]

INVOICE_CREATE_ALLOWANCES_CHARGES_ITEM_KIND_VALUES: set[
    InvoiceCreateAllowancesChargesItemKind
] = {
    "allowance",
    "charge",
}


def check_invoice_create_allowances_charges_item_kind(
    value: str,
) -> InvoiceCreateAllowancesChargesItemKind:
    if value in INVOICE_CREATE_ALLOWANCES_CHARGES_ITEM_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoiceCreateAllowancesChargesItemKind, value)
