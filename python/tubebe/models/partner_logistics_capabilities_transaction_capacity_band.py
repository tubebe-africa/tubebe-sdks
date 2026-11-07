# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerLogisticsCapabilitiesTransactionCapacityBand = Literal[
    "100k_plus", "10k_100k", "1k_10k", "under_1k"
]

PARTNER_LOGISTICS_CAPABILITIES_TRANSACTION_CAPACITY_BAND_VALUES: set[
    PartnerLogisticsCapabilitiesTransactionCapacityBand
] = {
    "100k_plus",
    "10k_100k",
    "1k_10k",
    "under_1k",
}


def check_partner_logistics_capabilities_transaction_capacity_band(
    value: str,
) -> PartnerLogisticsCapabilitiesTransactionCapacityBand:
    if value in PARTNER_LOGISTICS_CAPABILITIES_TRANSACTION_CAPACITY_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerLogisticsCapabilitiesTransactionCapacityBand, value)
