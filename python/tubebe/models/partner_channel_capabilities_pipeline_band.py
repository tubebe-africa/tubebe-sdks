# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerChannelCapabilitiesPipelineBand = Literal["11_50", "1_10", "201_plus", "51_200"]

PARTNER_CHANNEL_CAPABILITIES_PIPELINE_BAND_VALUES: set[
    PartnerChannelCapabilitiesPipelineBand
] = {
    "11_50",
    "1_10",
    "201_plus",
    "51_200",
}


def check_partner_channel_capabilities_pipeline_band(
    value: str,
) -> PartnerChannelCapabilitiesPipelineBand:
    if value in PARTNER_CHANNEL_CAPABILITIES_PIPELINE_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerChannelCapabilitiesPipelineBand, value)
