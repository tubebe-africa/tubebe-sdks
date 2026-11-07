# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInitiationTerminalType1Basis = Literal[
    "checkout_expired", "never_sent", "paystack_verify", "provider_refused", "stk_query"
]

PAYMENT_INITIATION_TERMINAL_TYPE_1_BASIS_VALUES: set[
    PaymentInitiationTerminalType1Basis
] = {
    "checkout_expired",
    "never_sent",
    "paystack_verify",
    "provider_refused",
    "stk_query",
}


def check_payment_initiation_terminal_type_1_basis(
    value: str,
) -> PaymentInitiationTerminalType1Basis:
    if value in PAYMENT_INITIATION_TERMINAL_TYPE_1_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInitiationTerminalType1Basis, value)
