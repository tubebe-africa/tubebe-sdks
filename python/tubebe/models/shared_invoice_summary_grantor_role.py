# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedInvoiceSummaryGrantorRole = Literal["buyer", "seller"]

SHARED_INVOICE_SUMMARY_GRANTOR_ROLE_VALUES: set[SharedInvoiceSummaryGrantorRole] = {
    "buyer",
    "seller",
}


def check_shared_invoice_summary_grantor_role(
    value: str,
) -> SharedInvoiceSummaryGrantorRole:
    if value in SHARED_INVOICE_SUMMARY_GRANTOR_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedInvoiceSummaryGrantorRole, value)
