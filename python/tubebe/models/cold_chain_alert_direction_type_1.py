# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ColdChainAlertDirectionType1 = Literal["above", "below"]

COLD_CHAIN_ALERT_DIRECTION_TYPE_1_VALUES: set[ColdChainAlertDirectionType1] = {
    "above",
    "below",
}


def check_cold_chain_alert_direction_type_1(value: str) -> ColdChainAlertDirectionType1:
    if value in COLD_CHAIN_ALERT_DIRECTION_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ColdChainAlertDirectionType1, value)
