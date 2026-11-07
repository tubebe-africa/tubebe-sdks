# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

HealthProductInputCategory = Literal[
    "cosmetic", "herbal", "ivd", "medical_device", "medicine"
]

HEALTH_PRODUCT_INPUT_CATEGORY_VALUES: set[HealthProductInputCategory] = {
    "cosmetic",
    "herbal",
    "ivd",
    "medical_device",
    "medicine",
}


def check_health_product_input_category(value: str) -> HealthProductInputCategory:
    if value in HEALTH_PRODUCT_INPUT_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(HealthProductInputCategory, value)
