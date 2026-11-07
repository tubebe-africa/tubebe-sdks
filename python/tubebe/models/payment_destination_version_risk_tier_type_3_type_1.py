# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationVersionRiskTierType3Type1 = Literal["high", "low", "medium"]

PAYMENT_DESTINATION_VERSION_RISK_TIER_TYPE_3_TYPE_1_VALUES: set[
    PaymentDestinationVersionRiskTierType3Type1
] = {
    "high",
    "low",
    "medium",
}


def check_payment_destination_version_risk_tier_type_3_type_1(
    value: str,
) -> PaymentDestinationVersionRiskTierType3Type1:
    if value in PAYMENT_DESTINATION_VERSION_RISK_TIER_TYPE_3_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationVersionRiskTierType3Type1, value)
