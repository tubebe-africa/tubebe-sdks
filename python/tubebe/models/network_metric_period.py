# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkMetricPeriod = Literal["month", "point_in_time"]

NETWORK_METRIC_PERIOD_VALUES: set[NetworkMetricPeriod] = {
    "month",
    "point_in_time",
}


def check_network_metric_period(value: str) -> NetworkMetricPeriod:
    if value in NETWORK_METRIC_PERIOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkMetricPeriod, value)
