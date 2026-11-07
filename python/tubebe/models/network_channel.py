# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkChannel = Literal[
    "direct_to_retail", "distributors", "export", "online", "own_outlets", "wholesalers"
]

NETWORK_CHANNEL_VALUES: set[NetworkChannel] = {
    "direct_to_retail",
    "distributors",
    "export",
    "online",
    "own_outlets",
    "wholesalers",
}


def check_network_channel(value: str) -> NetworkChannel:
    if value in NETWORK_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkChannel, value)
