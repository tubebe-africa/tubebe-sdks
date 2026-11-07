# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerCategory = Literal[
    "bank_lender",
    "channel_distribution",
    "consultant",
    "developer",
    "fintech",
    "hardware",
    "insurer",
    "integrator",
    "isv",
    "logistics_technology",
    "msp",
    "payment_provider",
]

PARTNER_CATEGORY_VALUES: set[PartnerCategory] = {
    "bank_lender",
    "channel_distribution",
    "consultant",
    "developer",
    "fintech",
    "hardware",
    "insurer",
    "integrator",
    "isv",
    "logistics_technology",
    "msp",
    "payment_provider",
}


def check_partner_category(value: str) -> PartnerCategory:
    if value in PARTNER_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerCategory, value)
