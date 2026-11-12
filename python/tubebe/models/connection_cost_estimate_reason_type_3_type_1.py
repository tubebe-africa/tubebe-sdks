# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCostEstimateReasonType3Type1 = Literal[
    "billing_exemption", "no_contract", "no_price_in_force", "price_book_off"
]

CONNECTION_COST_ESTIMATE_REASON_TYPE_3_TYPE_1_VALUES: set[
    ConnectionCostEstimateReasonType3Type1
] = {
    "billing_exemption",
    "no_contract",
    "no_price_in_force",
    "price_book_off",
}


def check_connection_cost_estimate_reason_type_3_type_1(
    value: str,
) -> ConnectionCostEstimateReasonType3Type1:
    if value in CONNECTION_COST_ESTIMATE_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCostEstimateReasonType3Type1, value)
