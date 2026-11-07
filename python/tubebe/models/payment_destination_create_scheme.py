# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationCreateScheme = Literal[
    "bank_account", "mpesa_paybill", "mpesa_phone", "mpesa_till"
]

PAYMENT_DESTINATION_CREATE_SCHEME_VALUES: set[PaymentDestinationCreateScheme] = {
    "bank_account",
    "mpesa_paybill",
    "mpesa_phone",
    "mpesa_till",
}


def check_payment_destination_create_scheme(
    value: str,
) -> PaymentDestinationCreateScheme:
    if value in PAYMENT_DESTINATION_CREATE_SCHEME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationCreateScheme, value)
