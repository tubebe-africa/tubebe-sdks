# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkGoal = Literal[
    "build_on_tubebe",
    "connect_systems",
    "cross_border",
    "deliveries",
    "grow_distribution",
    "join_trade",
    "manage_orders",
    "manage_stock",
    "payments_finance_insurance",
    "regulatory_oversight",
    "sell_online",
    "visibility",
    "warehouse",
]

NETWORK_GOAL_VALUES: set[NetworkGoal] = {
    "build_on_tubebe",
    "connect_systems",
    "cross_border",
    "deliveries",
    "grow_distribution",
    "join_trade",
    "manage_orders",
    "manage_stock",
    "payments_finance_insurance",
    "regulatory_oversight",
    "sell_online",
    "visibility",
    "warehouse",
}


def check_network_goal(value: str) -> NetworkGoal:
    if value in NETWORK_GOAL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkGoal, value)
