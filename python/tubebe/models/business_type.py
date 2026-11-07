# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BusinessType = Literal[
    "auditor",
    "consolidator",
    "distributor",
    "exporter",
    "finance",
    "importer",
    "insurer",
    "logistics",
    "manufacturer",
    "other",
    "regulator",
    "retailer",
]

BUSINESS_TYPE_VALUES: set[BusinessType] = {
    "auditor",
    "consolidator",
    "distributor",
    "exporter",
    "finance",
    "importer",
    "insurer",
    "logistics",
    "manufacturer",
    "other",
    "regulator",
    "retailer",
}


def check_business_type(value: str) -> BusinessType:
    if value in BUSINESS_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BusinessType, value)
