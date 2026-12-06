# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductCreateRegulatedCategory = Literal["alcohol", "tobacco"]

PRODUCT_CREATE_REGULATED_CATEGORY_VALUES: set[ProductCreateRegulatedCategory] = {
    "alcohol",
    "tobacco",
}


def check_product_create_regulated_category(
    value: str,
) -> ProductCreateRegulatedCategory:
    if value in PRODUCT_CREATE_REGULATED_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductCreateRegulatedCategory, value)
