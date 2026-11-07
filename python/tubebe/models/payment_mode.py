# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentMode = Literal[
    "card_split", "controlled_collection", "merchant_direct", "tubebe_revenue"
]

PAYMENT_MODE_VALUES: set[PaymentMode] = {
    "card_split",
    "controlled_collection",
    "merchant_direct",
    "tubebe_revenue",
}


def check_payment_mode(value: str) -> PaymentMode:
    if value in PAYMENT_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentMode, value)
