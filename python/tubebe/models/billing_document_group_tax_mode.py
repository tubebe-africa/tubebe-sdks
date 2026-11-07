# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BillingDocumentGroupTaxMode = Literal["exclusive", "inclusive"]

BILLING_DOCUMENT_GROUP_TAX_MODE_VALUES: set[BillingDocumentGroupTaxMode] = {
    "exclusive",
    "inclusive",
}


def check_billing_document_group_tax_mode(value: str) -> BillingDocumentGroupTaxMode:
    if value in BILLING_DOCUMENT_GROUP_TAX_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BillingDocumentGroupTaxMode, value)
