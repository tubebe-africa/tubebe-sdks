# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkExportSource = Literal["both", "consolidated_from_producers", "own_production"]

NETWORK_EXPORT_SOURCE_VALUES: set[NetworkExportSource] = {
    "both",
    "consolidated_from_producers",
    "own_production",
}


def check_network_export_source(value: str) -> NetworkExportSource:
    if value in NETWORK_EXPORT_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkExportSource, value)
