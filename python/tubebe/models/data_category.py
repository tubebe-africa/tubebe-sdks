# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DataCategory = Literal[
    "contacts",
    "deliveries",
    "inventory",
    "invoices",
    "locations",
    "orders",
    "organisation",
    "payments",
    "prices",
    "products",
    "proof_of_delivery",
    "serials",
    "shipments",
    "temperature_readings",
    "trace_records",
]

DATA_CATEGORY_VALUES: set[DataCategory] = {
    "contacts",
    "deliveries",
    "inventory",
    "invoices",
    "locations",
    "orders",
    "organisation",
    "payments",
    "prices",
    "products",
    "proof_of_delivery",
    "serials",
    "shipments",
    "temperature_readings",
    "trace_records",
}


def check_data_category(value: str) -> DataCategory:
    if value in DATA_CATEGORY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DataCategory, value)
