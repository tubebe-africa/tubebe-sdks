# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInitiationChannel = Literal["card_checkout", "mpesa_stk"]

PAYMENT_INITIATION_CHANNEL_VALUES: set[PaymentInitiationChannel] = {
    "card_checkout",
    "mpesa_stk",
}


def check_payment_initiation_channel(value: str) -> PaymentInitiationChannel:
    if value in PAYMENT_INITIATION_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInitiationChannel, value)
