# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkIndustry = Literal[
    "agriculture",
    "apparel",
    "automotive",
    "construction",
    "electronics",
    "energy",
    "finance",
    "fmcg",
    "food_beverage",
    "logistics",
    "manufacturing",
    "other",
    "pharma_health",
    "public_sector",
    "retail_ecommerce",
]

NETWORK_INDUSTRY_VALUES: set[NetworkIndustry] = {
    "agriculture",
    "apparel",
    "automotive",
    "construction",
    "electronics",
    "energy",
    "finance",
    "fmcg",
    "food_beverage",
    "logistics",
    "manufacturing",
    "other",
    "pharma_health",
    "public_sector",
    "retail_ecommerce",
}


def check_network_industry(value: str) -> NetworkIndustry:
    if value in NETWORK_INDUSTRY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkIndustry, value)
