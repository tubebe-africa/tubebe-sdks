# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceTier = Literal[
    "cash_attested",
    "document_supported",
    "provider_confirmed",
    "recheck_verified",
    "self_reported",
    "statement_reconciled",
    "supplier_confirmed",
]

EVIDENCE_TIER_VALUES: set[EvidenceTier] = {
    "cash_attested",
    "document_supported",
    "provider_confirmed",
    "recheck_verified",
    "self_reported",
    "statement_reconciled",
    "supplier_confirmed",
}


def check_evidence_tier(value: str) -> EvidenceTier:
    if value in EVIDENCE_TIER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceTier, value)
