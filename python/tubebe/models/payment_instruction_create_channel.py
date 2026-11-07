# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInstructionCreateChannel = Literal[
    "bank_transfer",
    "card_checkout",
    "cash_on_delivery",
    "mpesa_paybill_manual",
    "mpesa_stk",
]

PAYMENT_INSTRUCTION_CREATE_CHANNEL_VALUES: set[PaymentInstructionCreateChannel] = {
    "bank_transfer",
    "card_checkout",
    "cash_on_delivery",
    "mpesa_paybill_manual",
    "mpesa_stk",
}


def check_payment_instruction_create_channel(
    value: str,
) -> PaymentInstructionCreateChannel:
    if value in PAYMENT_INSTRUCTION_CREATE_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInstructionCreateChannel, value)
