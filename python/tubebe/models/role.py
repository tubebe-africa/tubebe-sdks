# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Role = Literal[
    "admin", "dispatch", "driver", "finance", "orders", "regulator_reader", "viewer"
]

ROLE_VALUES: set[Role] = {
    "admin",
    "dispatch",
    "driver",
    "finance",
    "orders",
    "regulator_reader",
    "viewer",
}


def check_role(value: str) -> Role:
    if value in ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Role, value)
