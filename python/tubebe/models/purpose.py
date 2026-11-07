# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Purpose = Literal[
    "audit",
    "insurance_claim",
    "insurance_underwriting",
    "regulatory_compliance",
    "supply_chain_traceability",
    "trade_finance_assessment",
]

PURPOSE_VALUES: set[Purpose] = {
    "audit",
    "insurance_claim",
    "insurance_underwriting",
    "regulatory_compliance",
    "supply_chain_traceability",
    "trade_finance_assessment",
}


def check_purpose(value: str) -> Purpose:
    if value in PURPOSE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Purpose, value)
