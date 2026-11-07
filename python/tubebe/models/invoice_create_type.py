# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoiceCreateType = Literal["commercial", "credit_note"]

INVOICE_CREATE_TYPE_VALUES: set[InvoiceCreateType] = {
    "commercial",
    "credit_note",
}


def check_invoice_create_type(value: str) -> InvoiceCreateType:
    if value in INVOICE_CREATE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoiceCreateType, value)
