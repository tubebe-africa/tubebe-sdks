# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProposition = Literal[
    "build_app",
    "co_sell",
    "develop_connector",
    "integrate_clients",
    "offer_financial_services",
    "provide_managed_service",
    "publish_solution",
    "refer_or_resell",
    "supply_hardware",
]

PARTNER_PROPOSITION_VALUES: set[PartnerProposition] = {
    "build_app",
    "co_sell",
    "develop_connector",
    "integrate_clients",
    "offer_financial_services",
    "provide_managed_service",
    "publish_solution",
    "refer_or_resell",
    "supply_hardware",
}


def check_partner_proposition(value: str) -> PartnerProposition:
    if value in PARTNER_PROPOSITION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProposition, value)
