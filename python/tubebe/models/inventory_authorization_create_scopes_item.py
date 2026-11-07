# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InventoryAuthorizationCreateScopesItem = Literal["reorder_signals", "stock_levels"]

INVENTORY_AUTHORIZATION_CREATE_SCOPES_ITEM_VALUES: set[
    InventoryAuthorizationCreateScopesItem
] = {
    "reorder_signals",
    "stock_levels",
}


def check_inventory_authorization_create_scopes_item(
    value: str,
) -> InventoryAuthorizationCreateScopesItem:
    if value in INVENTORY_AUTHORIZATION_CREATE_SCOPES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InventoryAuthorizationCreateScopesItem, value)
