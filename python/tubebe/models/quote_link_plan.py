# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

QuoteLinkPlan = Literal[
    "enterprise", "essentials", "growth", "pay_as_you_go", "regulated_government"
]

QUOTE_LINK_PLAN_VALUES: set[QuoteLinkPlan] = {
    "enterprise",
    "essentials",
    "growth",
    "pay_as_you_go",
    "regulated_government",
}


def check_quote_link_plan(value: str) -> QuoteLinkPlan:
    if value in QUOTE_LINK_PLAN_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(QuoteLinkPlan, value)
