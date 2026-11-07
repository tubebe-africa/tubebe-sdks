# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EntitlementsPlan = Literal[
    "developer",
    "enterprise",
    "essentials",
    "growth",
    "pay_as_you_go",
    "pilot",
    "regulated_government",
    "sponsored",
]

ENTITLEMENTS_PLAN_VALUES: set[EntitlementsPlan] = {
    "developer",
    "enterprise",
    "essentials",
    "growth",
    "pay_as_you_go",
    "pilot",
    "regulated_government",
    "sponsored",
}


def check_entitlements_plan(value: str) -> EntitlementsPlan:
    if value in ENTITLEMENTS_PLAN_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EntitlementsPlan, value)
