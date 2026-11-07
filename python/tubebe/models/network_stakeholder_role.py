# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkStakeholderRole = Literal[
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
    "other",
    "producer",
    "regulator",
    "retailer",
    "trade_body",
    "transport_3pl",
    "warehouse",
    "wholesaler",
]

NETWORK_STAKEHOLDER_ROLE_VALUES: set[NetworkStakeholderRole] = {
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
    "other",
    "producer",
    "regulator",
    "retailer",
    "trade_body",
    "transport_3pl",
    "warehouse",
    "wholesaler",
}


def check_network_stakeholder_role(value: str) -> NetworkStakeholderRole:
    if value in NETWORK_STAKEHOLDER_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkStakeholderRole, value)
