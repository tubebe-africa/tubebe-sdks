# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoiceStatus = Literal["draft", "issued", "paid", "rejected", "validated", "void"]

INVOICE_STATUS_VALUES: set[InvoiceStatus] = {
    "draft",
    "issued",
    "paid",
    "rejected",
    "validated",
    "void",
}


def check_invoice_status(value: str) -> InvoiceStatus:
    if value in INVOICE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoiceStatus, value)
