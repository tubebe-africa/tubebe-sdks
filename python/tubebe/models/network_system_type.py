# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkSystemType = Literal[
    "accounting",
    "crm",
    "custom",
    "ecommerce",
    "erp",
    "oms",
    "payment",
    "pos",
    "telematics",
    "tms",
    "wms",
    "yms",
]

NETWORK_SYSTEM_TYPE_VALUES: set[NetworkSystemType] = {
    "accounting",
    "crm",
    "custom",
    "ecommerce",
    "erp",
    "oms",
    "payment",
    "pos",
    "telematics",
    "tms",
    "wms",
    "yms",
}


def check_network_system_type(value: str) -> NetworkSystemType:
    if value in NETWORK_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkSystemType, value)
