# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentEvidenceKind = Literal[
    "collected_on_delivery",
    "document_supported",
    "handed_over_to_supplier",
    "provider_notification",
    "provider_requery",
    "self_reported",
    "statement_line",
    "supplier_acknowledgement",
]

PAYMENT_EVIDENCE_KIND_VALUES: set[PaymentEvidenceKind] = {
    "collected_on_delivery",
    "document_supported",
    "handed_over_to_supplier",
    "provider_notification",
    "provider_requery",
    "self_reported",
    "statement_line",
    "supplier_acknowledgement",
}


def check_payment_evidence_kind(value: str) -> PaymentEvidenceKind:
    if value in PAYMENT_EVIDENCE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentEvidenceKind, value)
