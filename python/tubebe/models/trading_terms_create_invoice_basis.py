# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsCreateInvoiceBasis = Literal["accepted", "delivered"]

TRADING_TERMS_CREATE_INVOICE_BASIS_VALUES: set[TradingTermsCreateInvoiceBasis] = {
    "accepted",
    "delivered",
}


def check_trading_terms_create_invoice_basis(
    value: str,
) -> TradingTermsCreateInvoiceBasis:
    if value in TRADING_TERMS_CREATE_INVOICE_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsCreateInvoiceBasis, value)
