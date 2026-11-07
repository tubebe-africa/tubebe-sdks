# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInventoryAuthorizationsRole = Literal["grantee", "grantor"]

LIST_INVENTORY_AUTHORIZATIONS_ROLE_VALUES: set[ListInventoryAuthorizationsRole] = {
    "grantee",
    "grantor",
}


def check_list_inventory_authorizations_role(
    value: str,
) -> ListInventoryAuthorizationsRole:
    if value in LIST_INVENTORY_AUTHORIZATIONS_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInventoryAuthorizationsRole, value)
