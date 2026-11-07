# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TradingTermsUpdateInvoiceBasis = Literal["accepted", "delivered"]

TRADING_TERMS_UPDATE_INVOICE_BASIS_VALUES: set[TradingTermsUpdateInvoiceBasis] = {
    "accepted",
    "delivered",
}


def check_trading_terms_update_invoice_basis(
    value: str,
) -> TradingTermsUpdateInvoiceBasis:
    if value in TRADING_TERMS_UPDATE_INVOICE_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TradingTermsUpdateInvoiceBasis, value)
