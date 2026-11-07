# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InventoryAuthorizationStatus = Literal["active", "expired", "revoked"]

INVENTORY_AUTHORIZATION_STATUS_VALUES: set[InventoryAuthorizationStatus] = {
    "active",
    "expired",
    "revoked",
}


def check_inventory_authorization_status(value: str) -> InventoryAuthorizationStatus:
    if value in INVENTORY_AUTHORIZATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InventoryAuthorizationStatus, value)
