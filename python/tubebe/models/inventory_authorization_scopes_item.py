# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InventoryAuthorizationScopesItem = Literal["reorder_signals", "stock_levels"]

INVENTORY_AUTHORIZATION_SCOPES_ITEM_VALUES: set[InventoryAuthorizationScopesItem] = {
    "reorder_signals",
    "stock_levels",
}


def check_inventory_authorization_scopes_item(
    value: str,
) -> InventoryAuthorizationScopesItem:
    if value in INVENTORY_AUTHORIZATION_SCOPES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InventoryAuthorizationScopesItem, value)
