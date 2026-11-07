# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkJurisdictionLevel = Literal["county", "international", "national", "regional"]

NETWORK_JURISDICTION_LEVEL_VALUES: set[NetworkJurisdictionLevel] = {
    "county",
    "international",
    "national",
    "regional",
}


def check_network_jurisdiction_level(value: str) -> NetworkJurisdictionLevel:
    if value in NETWORK_JURISDICTION_LEVEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkJurisdictionLevel, value)
