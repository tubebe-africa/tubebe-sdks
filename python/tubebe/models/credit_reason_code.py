# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CreditReasonCode = Literal[
    "damaged",
    "missing_data",
    "missing_quantity",
    "raw_material_shortage",
    "refund",
    "wasted",
]

CREDIT_REASON_CODE_VALUES: set[CreditReasonCode] = {
    "damaged",
    "missing_data",
    "missing_quantity",
    "raw_material_shortage",
    "refund",
    "wasted",
}


def check_credit_reason_code(value: str) -> CreditReasonCode:
    if value in CREDIT_REASON_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CreditReasonCode, value)
