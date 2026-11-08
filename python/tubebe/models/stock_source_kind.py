# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockSourceKind = Literal["external", "tubebe"]

STOCK_SOURCE_KIND_VALUES: set[StockSourceKind] = {
    "external",
    "tubebe",
}


def check_stock_source_kind(value: str) -> StockSourceKind:
    if value in STOCK_SOURCE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockSourceKind, value)
