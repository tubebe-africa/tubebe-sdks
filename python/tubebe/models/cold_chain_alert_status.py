# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ColdChainAlertStatus = Literal["closed", "open", "superseded"]

COLD_CHAIN_ALERT_STATUS_VALUES: set[ColdChainAlertStatus] = {
    "closed",
    "open",
    "superseded",
}


def check_cold_chain_alert_status(value: str) -> ColdChainAlertStatus:
    if value in COLD_CHAIN_ALERT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ColdChainAlertStatus, value)
