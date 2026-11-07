# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInitiationProvider = Literal["daraja", "paystack"]

PAYMENT_INITIATION_PROVIDER_VALUES: set[PaymentInitiationProvider] = {
    "daraja",
    "paystack",
}


def check_payment_initiation_provider(value: str) -> PaymentInitiationProvider:
    if value in PAYMENT_INITIATION_PROVIDER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInitiationProvider, value)
