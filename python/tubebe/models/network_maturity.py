# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMaturity = Literal[
    "accounting_software",
    "erp",
    "erp_with_execution",
    "excel",
    "mixed",
    "own_platform",
    "paper_whatsapp",
]

NETWORK_MATURITY_VALUES: set[NetworkMaturity] = {
    "accounting_software",
    "erp",
    "erp_with_execution",
    "excel",
    "mixed",
    "own_platform",
    "paper_whatsapp",
}


def check_network_maturity(value: str) -> NetworkMaturity:
    if value in NETWORK_MATURITY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMaturity, value)
