# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentInstructionStatus = Literal[
    "expired", "issued", "outcome_unknown", "prompt_failed", "prompt_sent", "queued"
]

PAYMENT_INSTRUCTION_STATUS_VALUES: set[PaymentInstructionStatus] = {
    "expired",
    "issued",
    "outcome_unknown",
    "prompt_failed",
    "prompt_sent",
    "queued",
}


def check_payment_instruction_status(value: str) -> PaymentInstructionStatus:
    if value in PAYMENT_INSTRUCTION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentInstructionStatus, value)
