# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentReviewReason = Literal[
    "duplicate_payment",
    "evidence_conflict",
    "expiry_with_open_instruction",
    "inquiry_exhausted",
    "inquiry_timeout",
    "late_after_attempt_terminal",
    "late_after_cancel",
    "late_after_expiry",
    "late_after_failure",
    "late_after_resolution",
    "provider_outage",
    "stk_outcome_unknown",
    "unknown_result_code",
    "validation_timeout",
]

PAYMENT_REVIEW_REASON_VALUES: set[PaymentReviewReason] = {
    "duplicate_payment",
    "evidence_conflict",
    "expiry_with_open_instruction",
    "inquiry_exhausted",
    "inquiry_timeout",
    "late_after_attempt_terminal",
    "late_after_cancel",
    "late_after_expiry",
    "late_after_failure",
    "late_after_resolution",
    "provider_outage",
    "stk_outcome_unknown",
    "unknown_result_code",
    "validation_timeout",
}


def check_payment_review_reason(value: str) -> PaymentReviewReason:
    if value in PAYMENT_REVIEW_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentReviewReason, value)
