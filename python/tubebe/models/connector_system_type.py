# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorSystemType = Literal["ecommerce", "erp", "other", "pos", "tms", "wms"]

CONNECTOR_SYSTEM_TYPE_VALUES: set[ConnectorSystemType] = {
    "ecommerce",
    "erp",
    "other",
    "pos",
    "tms",
    "wms",
}


def check_connector_system_type(value: str) -> ConnectorSystemType:
    if value in CONNECTOR_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorSystemType, value)
