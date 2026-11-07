# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkJourney = Literal[
    "J1", "J10", "J11", "J2", "J3", "J4", "J5", "J6", "J7", "J8", "J9"
]

NETWORK_JOURNEY_VALUES: set[NetworkJourney] = {
    "J1",
    "J10",
    "J11",
    "J2",
    "J3",
    "J4",
    "J5",
    "J6",
    "J7",
    "J8",
    "J9",
}


def check_network_journey(value: str) -> NetworkJourney:
    if value in NETWORK_JOURNEY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkJourney, value)
