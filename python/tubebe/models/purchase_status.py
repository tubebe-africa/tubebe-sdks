# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PurchaseStatus = Literal["confirmed", "failed", "pending", "rejected", "sending"]

PURCHASE_STATUS_VALUES: set[PurchaseStatus] = {
    "confirmed",
    "failed",
    "pending",
    "rejected",
    "sending",
}


def check_purchase_status(value: str) -> PurchaseStatus:
    if value in PURCHASE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PurchaseStatus, value)
