# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvoicePaidBasisType2Type1 = Literal["recheck_verified", "statement_reconciled"]

INVOICE_PAID_BASIS_TYPE_2_TYPE_1_VALUES: set[InvoicePaidBasisType2Type1] = {
    "recheck_verified",
    "statement_reconciled",
}


def check_invoice_paid_basis_type_2_type_1(value: str) -> InvoicePaidBasisType2Type1:
    if value in INVOICE_PAID_BASIS_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvoicePaidBasisType2Type1, value)
