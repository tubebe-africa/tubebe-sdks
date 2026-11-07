# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CustodianRole = Literal[
    "airline",
    "buyer",
    "carrier",
    "cold_store",
    "distributor",
    "exporter",
    "importer",
    "other",
    "pack_house",
    "port",
    "retailer",
    "shipping_line",
]

CUSTODIAN_ROLE_VALUES: set[CustodianRole] = {
    "airline",
    "buyer",
    "carrier",
    "cold_store",
    "distributor",
    "exporter",
    "importer",
    "other",
    "pack_house",
    "port",
    "retailer",
    "shipping_line",
}


def check_custodian_role(value: str) -> CustodianRole:
    if value in CUSTODIAN_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CustodianRole, value)
