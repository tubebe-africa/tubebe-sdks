# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoicePaymentMeansChannel = Literal[
    "card", "cash", "cheque", "credit_transfer", "direct_debit", "mobile_money", "other"
]

INVOICE_PAYMENT_MEANS_CHANNEL_VALUES: set[InvoicePaymentMeansChannel] = {
    "card",
    "cash",
    "cheque",
    "credit_transfer",
    "direct_debit",
    "mobile_money",
    "other",
}


def check_invoice_payment_means_channel(value: str) -> InvoicePaymentMeansChannel:
    if value in INVOICE_PAYMENT_MEANS_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoicePaymentMeansChannel, value)
