# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

AccessEventOperation = Literal[
    "compliance.read", "delivery.read", "invoice.read", "trade.read", "trades.list"
]

ACCESS_EVENT_OPERATION_VALUES: set[AccessEventOperation] = {
    "compliance.read",
    "delivery.read",
    "invoice.read",
    "trade.read",
    "trades.list",
}


def check_access_event_operation(value: str) -> AccessEventOperation:
    if value in ACCESS_EVENT_OPERATION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(AccessEventOperation, value)
