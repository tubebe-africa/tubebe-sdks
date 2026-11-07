# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductBatchMode = Literal["create", "upsert"]

PRODUCT_BATCH_MODE_VALUES: set[ProductBatchMode] = {
    "create",
    "upsert",
}


def check_product_batch_mode(value: str) -> ProductBatchMode:
    if value in PRODUCT_BATCH_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductBatchMode, value)
