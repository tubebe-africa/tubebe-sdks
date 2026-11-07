# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInstructionCreateLanguage = Literal["en", "sw"]

PAYMENT_INSTRUCTION_CREATE_LANGUAGE_VALUES: set[PaymentInstructionCreateLanguage] = {
    "en",
    "sw",
}


def check_payment_instruction_create_language(
    value: str,
) -> PaymentInstructionCreateLanguage:
    if value in PAYMENT_INSTRUCTION_CREATE_LANGUAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInstructionCreateLanguage, value)
