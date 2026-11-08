# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockOfRecordConfigSystemType = Literal[
    "ecommerce", "erp", "other", "pos", "tms", "wms"
]

STOCK_OF_RECORD_CONFIG_SYSTEM_TYPE_VALUES: set[StockOfRecordConfigSystemType] = {
    "ecommerce",
    "erp",
    "other",
    "pos",
    "tms",
    "wms",
}


def check_stock_of_record_config_system_type(
    value: str,
) -> StockOfRecordConfigSystemType:
    if value in STOCK_OF_RECORD_CONFIG_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockOfRecordConfigSystemType, value)
