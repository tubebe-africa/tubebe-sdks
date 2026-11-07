# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerRole = Literal[
    "developer", "hardware", "integrator", "isv", "msp", "payment_provider"
]

PARTNER_ROLE_VALUES: set[PartnerRole] = {
    "developer",
    "hardware",
    "integrator",
    "isv",
    "msp",
    "payment_provider",
}


def check_partner_role(value: str) -> PartnerRole:
    if value in PARTNER_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerRole, value)
