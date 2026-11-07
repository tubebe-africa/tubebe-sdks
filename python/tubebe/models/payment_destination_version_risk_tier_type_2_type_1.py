# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentDestinationVersionRiskTierType2Type1 = Literal["high", "low", "medium"]

PAYMENT_DESTINATION_VERSION_RISK_TIER_TYPE_2_TYPE_1_VALUES: set[
    PaymentDestinationVersionRiskTierType2Type1
] = {
    "high",
    "low",
    "medium",
}


def check_payment_destination_version_risk_tier_type_2_type_1(
    value: str,
) -> PaymentDestinationVersionRiskTierType2Type1:
    if value in PAYMENT_DESTINATION_VERSION_RISK_TIER_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentDestinationVersionRiskTierType2Type1, value)
