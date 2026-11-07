# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkSells = Literal["both", "export", "local"]

NETWORK_SELLS_VALUES: set[NetworkSells] = {
    "both",
    "export",
    "local",
}


def check_network_sells(value: str) -> NetworkSells:
    if value in NETWORK_SELLS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkSells, value)
