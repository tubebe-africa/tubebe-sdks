# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoiceAllowancesChargesItemKind = Literal["allowance", "charge"]

INVOICE_ALLOWANCES_CHARGES_ITEM_KIND_VALUES: set[InvoiceAllowancesChargesItemKind] = {
    "allowance",
    "charge",
}


def check_invoice_allowances_charges_item_kind(
    value: str,
) -> InvoiceAllowancesChargesItemKind:
    if value in INVOICE_ALLOWANCES_CHARGES_ITEM_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoiceAllowancesChargesItemKind, value)
