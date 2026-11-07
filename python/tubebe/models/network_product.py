# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkProduct = Literal[
    "channel_storefront",
    "connect",
    "connect_assisted",
    "developers",
    "flow",
    "network",
    "regulated_access",
    "systems_inventory",
    "systems_oms",
    "systems_wms",
    "traceability",
]

NETWORK_PRODUCT_VALUES: set[NetworkProduct] = {
    "channel_storefront",
    "connect",
    "connect_assisted",
    "developers",
    "flow",
    "network",
    "regulated_access",
    "systems_inventory",
    "systems_oms",
    "systems_wms",
    "traceability",
}


def check_network_product(value: str) -> NetworkProduct:
    if value in NETWORK_PRODUCT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkProduct, value)
