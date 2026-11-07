# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EntitlementsState = Literal[
    "active", "grace", "pending", "restricted", "suspended", "terminated"
]

ENTITLEMENTS_STATE_VALUES: set[EntitlementsState] = {
    "active",
    "grace",
    "pending",
    "restricted",
    "suspended",
    "terminated",
}


def check_entitlements_state(value: str) -> EntitlementsState:
    if value in ENTITLEMENTS_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EntitlementsState, value)
