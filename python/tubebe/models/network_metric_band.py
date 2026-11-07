# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMetricBand = Literal[
    "0_10",
    "1001_10000",
    "11_50",
    "201_1000",
    "51_200",
    "not_tracked",
    "over_10000",
    "prefer_not_to_say",
]

NETWORK_METRIC_BAND_VALUES: set[NetworkMetricBand] = {
    "0_10",
    "1001_10000",
    "11_50",
    "201_1000",
    "51_200",
    "not_tracked",
    "over_10000",
    "prefer_not_to_say",
}


def check_network_metric_band(value: str) -> NetworkMetricBand:
    if value in NETWORK_METRIC_BAND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMetricBand, value)
