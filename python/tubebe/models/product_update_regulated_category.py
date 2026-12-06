# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductUpdateRegulatedCategory = Literal["alcohol", "tobacco"]

PRODUCT_UPDATE_REGULATED_CATEGORY_VALUES: set[ProductUpdateRegulatedCategory] = {
    "alcohol",
    "tobacco",
}


def check_product_update_regulated_category(
    value: str,
) -> ProductUpdateRegulatedCategory:
    if value in PRODUCT_UPDATE_REGULATED_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductUpdateRegulatedCategory, value)
