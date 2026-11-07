# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentEvidenceSource = Literal[
    "buyer",
    "driver",
    "provider_notification",
    "provider_requery",
    "statement",
    "supplier",
]

PAYMENT_EVIDENCE_SOURCE_VALUES: set[PaymentEvidenceSource] = {
    "buyer",
    "driver",
    "provider_notification",
    "provider_requery",
    "statement",
    "supplier",
}


def check_payment_evidence_source(value: str) -> PaymentEvidenceSource:
    if value in PAYMENT_EVIDENCE_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentEvidenceSource, value)
