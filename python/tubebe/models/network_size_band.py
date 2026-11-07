# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkSizeBand = Literal["11_50", "251_1000", "2_10", "51_250", "over_1000", "solo"]

NETWORK_SIZE_BAND_VALUES: set[NetworkSizeBand] = {
    "11_50",
    "251_1000",
    "2_10",
    "51_250",
    "over_1000",
    "solo",
}


def check_network_size_band(value: str) -> NetworkSizeBand:
    if value in NETWORK_SIZE_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkSizeBand, value)
