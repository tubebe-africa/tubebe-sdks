# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockSkipReason = Literal[
    "before_reporting_started",
    "branch_not_reporting",
    "direction_mismatch",
    "no_fiscal_branch",
    "no_item_class",
    "no_item_code",
    "no_tax_code",
    "not_encodable",
    "not_reported_type",
    "product_not_own",
    "service_item",
]

STOCK_SKIP_REASON_VALUES: set[StockSkipReason] = {
    "before_reporting_started",
    "branch_not_reporting",
    "direction_mismatch",
    "no_fiscal_branch",
    "no_item_class",
    "no_item_code",
    "no_tax_code",
    "not_encodable",
    "not_reported_type",
    "product_not_own",
    "service_item",
}


def check_stock_skip_reason(value: str) -> StockSkipReason:
    if value in STOCK_SKIP_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockSkipReason, value)
