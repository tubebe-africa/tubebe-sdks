# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductCreateItemType = Literal["goods", "raw_material", "service"]

PRODUCT_CREATE_ITEM_TYPE_VALUES: set[ProductCreateItemType] = {
    "goods",
    "raw_material",
    "service",
}


def check_product_create_item_type(value: str) -> ProductCreateItemType:
    if value in PRODUCT_CREATE_ITEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductCreateItemType, value)
