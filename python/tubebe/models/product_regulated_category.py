# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductRegulatedCategory = Literal["alcohol", "tobacco"]

PRODUCT_REGULATED_CATEGORY_VALUES: set[ProductRegulatedCategory] = {
    "alcohol",
    "tobacco",
}


def check_product_regulated_category(value: str) -> ProductRegulatedCategory:
    if value in PRODUCT_REGULATED_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductRegulatedCategory, value)
