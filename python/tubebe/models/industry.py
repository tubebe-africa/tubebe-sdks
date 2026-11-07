# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Industry = Literal[
    "agriculture",
    "construction",
    "energy",
    "financial_services",
    "fmcg",
    "healthcare",
    "horticulture",
    "hospitality",
    "logistics",
    "manufacturing",
    "other",
    "pharmaceuticals",
    "retail",
    "wholesale",
]

INDUSTRY_VALUES: set[Industry] = {
    "agriculture",
    "construction",
    "energy",
    "financial_services",
    "fmcg",
    "healthcare",
    "horticulture",
    "hospitality",
    "logistics",
    "manufacturing",
    "other",
    "pharmaceuticals",
    "retail",
    "wholesale",
}


def check_industry(value: str) -> Industry:
    if value in INDUSTRY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Industry, value)
