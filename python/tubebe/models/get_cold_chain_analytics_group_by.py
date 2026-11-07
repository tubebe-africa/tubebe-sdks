# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

GetColdChainAnalyticsGroupBy = Literal[
    "carrier", "consignment", "custodian", "day", "lane", "pack_house"
]

GET_COLD_CHAIN_ANALYTICS_GROUP_BY_VALUES: set[GetColdChainAnalyticsGroupBy] = {
    "carrier",
    "consignment",
    "custodian",
    "day",
    "lane",
    "pack_house",
}


def check_get_cold_chain_analytics_group_by(value: str) -> GetColdChainAnalyticsGroupBy:
    if value in GET_COLD_CHAIN_ANALYTICS_GROUP_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(GetColdChainAnalyticsGroupBy, value)
