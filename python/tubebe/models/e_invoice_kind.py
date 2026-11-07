# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EInvoiceKind = Literal["credit_note", "sale"]

E_INVOICE_KIND_VALUES: set[EInvoiceKind] = {
    "credit_note",
    "sale",
}


def check_e_invoice_kind(value: str) -> EInvoiceKind:
    if value in E_INVOICE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EInvoiceKind, value)
