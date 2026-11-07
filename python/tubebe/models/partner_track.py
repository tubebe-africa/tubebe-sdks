# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerTrack = Literal[
    "build", "grow_network", "integrate", "power_transactions", "supply_technology"
]

PARTNER_TRACK_VALUES: set[PartnerTrack] = {
    "build",
    "grow_network",
    "integrate",
    "power_transactions",
    "supply_technology",
}


def check_partner_track(value: str) -> PartnerTrack:
    if value in PARTNER_TRACK_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerTrack, value)
