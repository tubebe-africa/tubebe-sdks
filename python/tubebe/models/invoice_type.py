# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoiceType = Literal["commercial", "credit_note"]

INVOICE_TYPE_VALUES: set[InvoiceType] = {
    "commercial",
    "credit_note",
}


def check_invoice_type(value: str) -> InvoiceType:
    if value in INVOICE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoiceType, value)
