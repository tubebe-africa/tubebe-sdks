# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Package = Literal[
    "compliance_overview",
    "epod_summary",
    "invoice_lines",
    "invoice_summary",
    "order_lines",
    "payment_status",
    "shipment_status",
    "trade_summary",
]

PACKAGE_VALUES: set[Package] = {
    "compliance_overview",
    "epod_summary",
    "invoice_lines",
    "invoice_summary",
    "order_lines",
    "payment_status",
    "shipment_status",
    "trade_summary",
}


def check_package(value: str) -> Package:
    if value in PACKAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Package, value)
