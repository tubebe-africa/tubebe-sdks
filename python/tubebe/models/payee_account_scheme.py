# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PayeeAccountScheme = Literal["bank_account", "iban", "mpesa_paybill", "mpesa_till"]

PAYEE_ACCOUNT_SCHEME_VALUES: set[PayeeAccountScheme] = {
    "bank_account",
    "iban",
    "mpesa_paybill",
    "mpesa_till",
}


def check_payee_account_scheme(value: str) -> PayeeAccountScheme:
    if value in PAYEE_ACCOUNT_SCHEME_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PayeeAccountScheme, value)
