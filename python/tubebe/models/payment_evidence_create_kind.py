# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentEvidenceCreateKind = Literal["document_supported", "self_reported"]

PAYMENT_EVIDENCE_CREATE_KIND_VALUES: set[PaymentEvidenceCreateKind] = {
    "document_supported",
    "self_reported",
}


def check_payment_evidence_create_kind(value: str) -> PaymentEvidenceCreateKind:
    if value in PAYMENT_EVIDENCE_CREATE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentEvidenceCreateKind, value)
