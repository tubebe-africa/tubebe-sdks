# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoicePaymentStatus = Literal[
    "paid",
    "partially_verified",
    "refunded",
    "reversed",
    "settled",
    "supplier_acknowledged",
    "unpaid",
]

INVOICE_PAYMENT_STATUS_VALUES: set[InvoicePaymentStatus] = {
    "paid",
    "partially_verified",
    "refunded",
    "reversed",
    "settled",
    "supplier_acknowledged",
    "unpaid",
}


def check_invoice_payment_status(value: str) -> InvoicePaymentStatus:
    if value in INVOICE_PAYMENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoicePaymentStatus, value)
