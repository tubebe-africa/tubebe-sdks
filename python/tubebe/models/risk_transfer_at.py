# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RiskTransferAt = Literal["port_of_discharge", "port_of_loading"]

RISK_TRANSFER_AT_VALUES: set[RiskTransferAt] = {
    "port_of_discharge",
    "port_of_loading",
}


def check_risk_transfer_at(value: str) -> RiskTransferAt:
    if value in RISK_TRANSFER_AT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RiskTransferAt, value)
