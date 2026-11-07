# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RiskTransferStatus = Literal["passed", "pending"]

RISK_TRANSFER_STATUS_VALUES: set[RiskTransferStatus] = {
    "passed",
    "pending",
}


def check_risk_transfer_status(value: str) -> RiskTransferStatus:
    if value in RISK_TRANSFER_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RiskTransferStatus, value)
