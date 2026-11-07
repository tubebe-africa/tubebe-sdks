# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMandateArea = Literal[
    "agriculture_food_safety",
    "audit_assurance",
    "data_protection",
    "financial_services",
    "health_pharma",
    "other",
    "standards_quality",
    "tax_customs",
    "trade_licensing",
    "transport_safety",
]

NETWORK_MANDATE_AREA_VALUES: set[NetworkMandateArea] = {
    "agriculture_food_safety",
    "audit_assurance",
    "data_protection",
    "financial_services",
    "health_pharma",
    "other",
    "standards_quality",
    "tax_customs",
    "trade_licensing",
    "transport_safety",
}


def check_network_mandate_area(value: str) -> NetworkMandateArea:
    if value in NETWORK_MANDATE_AREA_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMandateArea, value)
