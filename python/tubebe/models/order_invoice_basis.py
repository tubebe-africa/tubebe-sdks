# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderInvoiceBasis = Literal["accepted", "delivered"]

ORDER_INVOICE_BASIS_VALUES: set[OrderInvoiceBasis] = {
    "accepted",
    "delivered",
}


def check_order_invoice_basis(value: str) -> OrderInvoiceBasis:
    if value in ORDER_INVOICE_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderInvoiceBasis, value)
