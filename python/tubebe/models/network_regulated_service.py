# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkRegulatedService = Literal[
    "asset_finance",
    "cargo_insurance",
    "credit_insurance",
    "goods_in_transit_insurance",
    "invoice_finance",
    "other",
    "payments",
    "trade_finance",
    "working_capital",
]

NETWORK_REGULATED_SERVICE_VALUES: set[NetworkRegulatedService] = {
    "asset_finance",
    "cargo_insurance",
    "credit_insurance",
    "goods_in_transit_insurance",
    "invoice_finance",
    "other",
    "payments",
    "trade_finance",
    "working_capital",
}


def check_network_regulated_service(value: str) -> NetworkRegulatedService:
    if value in NETWORK_REGULATED_SERVICE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkRegulatedService, value)
