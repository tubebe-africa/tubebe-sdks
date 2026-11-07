# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiRole = Literal[
    "auditor",
    "bank_lender",
    "consolidator",
    "distributor",
    "exporter",
    "freight_forwarder",
    "government",
    "importer",
    "insurer",
    "manufacturer",
    "producer",
    "regulator",
    "retailer",
    "trade_body",
    "transport_3pl",
    "warehouse",
    "wholesaler",
]

RFI_ROLE_VALUES: set[RfiRole] = {
    "auditor",
    "bank_lender",
    "consolidator",
    "distributor",
    "exporter",
    "freight_forwarder",
    "government",
    "importer",
    "insurer",
    "manufacturer",
    "producer",
    "regulator",
    "retailer",
    "trade_body",
    "transport_3pl",
    "warehouse",
    "wholesaler",
}


def check_rfi_role(value: str) -> RfiRole:
    if value in RFI_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiRole, value)
