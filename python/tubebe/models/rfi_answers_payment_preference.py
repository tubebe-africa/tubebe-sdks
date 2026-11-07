# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiAnswersPaymentPreference = Literal["monthly_invoice", "not_sure", "prepaid_credits"]

RFI_ANSWERS_PAYMENT_PREFERENCE_VALUES: set[RfiAnswersPaymentPreference] = {
    "monthly_invoice",
    "not_sure",
    "prepaid_credits",
}


def check_rfi_answers_payment_preference(value: str) -> RfiAnswersPaymentPreference:
    if value in RFI_ANSWERS_PAYMENT_PREFERENCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiAnswersPaymentPreference, value)
