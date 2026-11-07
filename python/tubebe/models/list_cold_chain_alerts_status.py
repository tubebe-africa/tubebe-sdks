# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListColdChainAlertsStatus = Literal["closed", "open", "superseded"]

LIST_COLD_CHAIN_ALERTS_STATUS_VALUES: set[ListColdChainAlertsStatus] = {
    "closed",
    "open",
    "superseded",
}


def check_list_cold_chain_alerts_status(value: str) -> ListColdChainAlertsStatus:
    if value in LIST_COLD_CHAIN_ALERTS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListColdChainAlertsStatus, value)
