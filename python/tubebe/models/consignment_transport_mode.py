# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentTransportMode = Literal["air", "road", "sea"]

CONSIGNMENT_TRANSPORT_MODE_VALUES: set[ConsignmentTransportMode] = {
    "air",
    "road",
    "sea",
}


def check_consignment_transport_mode(value: str) -> ConsignmentTransportMode:
    if value in CONSIGNMENT_TRANSPORT_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentTransportMode, value)
