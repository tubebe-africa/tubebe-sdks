# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BillingDocumentKind = Literal["monthly", "threshold"]

BILLING_DOCUMENT_KIND_VALUES: set[BillingDocumentKind] = {
    "monthly",
    "threshold",
}


def check_billing_document_kind(value: str) -> BillingDocumentKind:
    if value in BILLING_DOCUMENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BillingDocumentKind, value)
