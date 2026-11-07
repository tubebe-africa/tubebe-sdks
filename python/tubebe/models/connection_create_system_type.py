# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCreateSystemType = Literal["ecommerce", "erp", "other", "pos", "tms", "wms"]

CONNECTION_CREATE_SYSTEM_TYPE_VALUES: set[ConnectionCreateSystemType] = {
    "ecommerce",
    "erp",
    "other",
    "pos",
    "tms",
    "wms",
}


def check_connection_create_system_type(value: str) -> ConnectionCreateSystemType:
    if value in CONNECTION_CREATE_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCreateSystemType, value)
