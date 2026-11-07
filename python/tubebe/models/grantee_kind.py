# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

GranteeKind = Literal[
    "auditor",
    "bank",
    "buyer",
    "digital_lender",
    "insurance_broker",
    "insurer",
    "microfinance",
    "regulator",
    "sacco",
]

GRANTEE_KIND_VALUES: set[GranteeKind] = {
    "auditor",
    "bank",
    "buyer",
    "digital_lender",
    "insurance_broker",
    "insurer",
    "microfinance",
    "regulator",
    "sacco",
}


def check_grantee_kind(value: str) -> GranteeKind:
    if value in GRANTEE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(GranteeKind, value)
