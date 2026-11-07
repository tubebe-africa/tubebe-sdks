# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ColdChainAnalyticsGroupBy = Literal[
    "carrier", "consignment", "custodian", "day", "lane", "pack_house"
]

COLD_CHAIN_ANALYTICS_GROUP_BY_VALUES: set[ColdChainAnalyticsGroupBy] = {
    "carrier",
    "consignment",
    "custodian",
    "day",
    "lane",
    "pack_house",
}


def check_cold_chain_analytics_group_by(value: str) -> ColdChainAnalyticsGroupBy:
    if value in COLD_CHAIN_ANALYTICS_GROUP_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ColdChainAnalyticsGroupBy, value)
