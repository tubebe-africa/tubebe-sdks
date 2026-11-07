# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListColdChainAlertsKind = Literal[
    "cumulative_breach", "device_silent", "temperature_excursion"
]

LIST_COLD_CHAIN_ALERTS_KIND_VALUES: set[ListColdChainAlertsKind] = {
    "cumulative_breach",
    "device_silent",
    "temperature_excursion",
}


def check_list_cold_chain_alerts_kind(value: str) -> ListColdChainAlertsKind:
    if value in LIST_COLD_CHAIN_ALERTS_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListColdChainAlertsKind, value)
