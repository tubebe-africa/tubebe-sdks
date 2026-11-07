# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FundingMethod = Literal[
    "netted_from_collection",
    "postpaid_invoice",
    "prepaid_credits",
    "sponsor_invoice",
    "threshold_auto_collect",
]

FUNDING_METHOD_VALUES: set[FundingMethod] = {
    "netted_from_collection",
    "postpaid_invoice",
    "prepaid_credits",
    "sponsor_invoice",
    "threshold_auto_collect",
}


def check_funding_method(value: str) -> FundingMethod:
    if value in FUNDING_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FundingMethod, value)
