# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationScheme = Literal[
    "bank_account", "mpesa_paybill", "mpesa_phone", "mpesa_till"
]

PAYMENT_DESTINATION_SCHEME_VALUES: set[PaymentDestinationScheme] = {
    "bank_account",
    "mpesa_paybill",
    "mpesa_phone",
    "mpesa_till",
}


def check_payment_destination_scheme(value: str) -> PaymentDestinationScheme:
    if value in PAYMENT_DESTINATION_SCHEME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationScheme, value)
