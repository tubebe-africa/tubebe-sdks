# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockImportCreateReason = Literal[
    "correction",
    "damage",
    "expiry",
    "found",
    "loss",
    "opening",
    "other",
    "stocktake",
    "theft",
]

STOCK_IMPORT_CREATE_REASON_VALUES: set[StockImportCreateReason] = {
    "correction",
    "damage",
    "expiry",
    "found",
    "loss",
    "opening",
    "other",
    "stocktake",
    "theft",
}


def check_stock_import_create_reason(value: str) -> StockImportCreateReason:
    if value in STOCK_IMPORT_CREATE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockImportCreateReason, value)
