# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentPurpose = Literal["fee_invoice", "prepaid_topup", "trade"]

PAYMENT_PURPOSE_VALUES: set[PaymentPurpose] = {
    "fee_invoice",
    "prepaid_topup",
    "trade",
}


def check_payment_purpose(value: str) -> PaymentPurpose:
    if value in PAYMENT_PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentPurpose, value)
