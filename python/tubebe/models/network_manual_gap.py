# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkManualGap = Literal[
    "delivery", "invoicing", "orders", "retail_execution", "stock", "warehouse"
]

NETWORK_MANUAL_GAP_VALUES: set[NetworkManualGap] = {
    "delivery",
    "invoicing",
    "orders",
    "retail_execution",
    "stock",
    "warehouse",
}


def check_network_manual_gap(value: str) -> NetworkManualGap:
    if value in NETWORK_MANUAL_GAP_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkManualGap, value)
