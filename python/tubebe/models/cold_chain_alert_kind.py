# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ColdChainAlertKind = Literal[
    "cumulative_breach", "device_silent", "temperature_excursion"
]

COLD_CHAIN_ALERT_KIND_VALUES: set[ColdChainAlertKind] = {
    "cumulative_breach",
    "device_silent",
    "temperature_excursion",
}


def check_cold_chain_alert_kind(value: str) -> ColdChainAlertKind:
    if value in COLD_CHAIN_ALERT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ColdChainAlertKind, value)
