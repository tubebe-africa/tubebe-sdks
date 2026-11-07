# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FeeInvoicePaymentCreateChannel = Literal["card_checkout", "mpesa_stk"]

FEE_INVOICE_PAYMENT_CREATE_CHANNEL_VALUES: set[FeeInvoicePaymentCreateChannel] = {
    "card_checkout",
    "mpesa_stk",
}


def check_fee_invoice_payment_create_channel(
    value: str,
) -> FeeInvoicePaymentCreateChannel:
    if value in FEE_INVOICE_PAYMENT_CREATE_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FeeInvoicePaymentCreateChannel, value)
