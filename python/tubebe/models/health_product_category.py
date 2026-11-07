# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

HealthProductCategory = Literal[
    "cosmetic", "herbal", "ivd", "medical_device", "medicine"
]

HEALTH_PRODUCT_CATEGORY_VALUES: set[HealthProductCategory] = {
    "cosmetic",
    "herbal",
    "ivd",
    "medical_device",
    "medicine",
}


def check_health_product_category(value: str) -> HealthProductCategory:
    if value in HEALTH_PRODUCT_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(HealthProductCategory, value)
