# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductUpdateItemType = Literal["goods", "raw_material", "service"]

PRODUCT_UPDATE_ITEM_TYPE_VALUES: set[ProductUpdateItemType] = {
    "goods",
    "raw_material",
    "service",
}


def check_product_update_item_type(value: str) -> ProductUpdateItemType:
    if value in PRODUCT_UPDATE_ITEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductUpdateItemType, value)
