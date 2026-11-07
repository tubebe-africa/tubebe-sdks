# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ColdChainAlertDirectionType3Type1 = Literal["above", "below"]

COLD_CHAIN_ALERT_DIRECTION_TYPE_3_TYPE_1_VALUES: set[
    ColdChainAlertDirectionType3Type1
] = {
    "above",
    "below",
}


def check_cold_chain_alert_direction_type_3_type_1(
    value: str,
) -> ColdChainAlertDirectionType3Type1:
    if value in COLD_CHAIN_ALERT_DIRECTION_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ColdChainAlertDirectionType3Type1, value)
