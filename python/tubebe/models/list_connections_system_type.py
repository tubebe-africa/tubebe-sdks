# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListConnectionsSystemType = Literal["ecommerce", "erp", "other", "pos", "tms", "wms"]

LIST_CONNECTIONS_SYSTEM_TYPE_VALUES: set[ListConnectionsSystemType] = {
    "ecommerce",
    "erp",
    "other",
    "pos",
    "tms",
    "wms",
}


def check_list_connections_system_type(value: str) -> ListConnectionsSystemType:
    if value in LIST_CONNECTIONS_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListConnectionsSystemType, value)
