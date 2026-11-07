# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CashDeclarationCreateKind = Literal["collected_on_delivery", "handed_over_to_supplier"]

CASH_DECLARATION_CREATE_KIND_VALUES: set[CashDeclarationCreateKind] = {
    "collected_on_delivery",
    "handed_over_to_supplier",
}


def check_cash_declaration_create_kind(value: str) -> CashDeclarationCreateKind:
    if value in CASH_DECLARATION_CREATE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CashDeclarationCreateKind, value)
