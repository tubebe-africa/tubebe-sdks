# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInventoryAuthorizationsStatus = Literal["active", "expired", "revoked"]

LIST_INVENTORY_AUTHORIZATIONS_STATUS_VALUES: set[ListInventoryAuthorizationsStatus] = {
    "active",
    "expired",
    "revoked",
}


def check_list_inventory_authorizations_status(
    value: str,
) -> ListInventoryAuthorizationsStatus:
    if value in LIST_INVENTORY_AUTHORIZATIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInventoryAuthorizationsStatus, value)
