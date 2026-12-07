# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PurchaseKind = Literal["credit_note", "purchase"]

PURCHASE_KIND_VALUES: set[PurchaseKind] = {
    "credit_note",
    "purchase",
}


def check_purchase_kind(value: str) -> PurchaseKind:
    if value in PURCHASE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PurchaseKind, value)
