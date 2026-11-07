# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerChannelCapabilitiesReachBand = Literal["11_50", "1_10", "201_plus", "51_200"]

PARTNER_CHANNEL_CAPABILITIES_REACH_BAND_VALUES: set[
    PartnerChannelCapabilitiesReachBand
] = {
    "11_50",
    "1_10",
    "201_plus",
    "51_200",
}


def check_partner_channel_capabilities_reach_band(
    value: str,
) -> PartnerChannelCapabilitiesReachBand:
    if value in PARTNER_CHANNEL_CAPABILITIES_REACH_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerChannelCapabilitiesReachBand, value)
