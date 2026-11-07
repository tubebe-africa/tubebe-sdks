# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Capability = Literal[
    "authenticity",
    "deliveries",
    "e_invoices",
    "events",
    "inventory",
    "invoices",
    "locations",
    "orders",
    "payments",
    "people",
    "products",
    "shipments",
    "traceability",
    "trade_addresses",
]

CAPABILITY_VALUES: set[Capability] = {
    "authenticity",
    "deliveries",
    "e_invoices",
    "events",
    "inventory",
    "invoices",
    "locations",
    "orders",
    "payments",
    "people",
    "products",
    "shipments",
    "traceability",
    "trade_addresses",
}


def check_capability(value: str) -> Capability:
    if value in CAPABILITY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Capability, value)
