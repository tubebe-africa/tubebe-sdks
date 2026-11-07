# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentInputTransportMode = Literal["air", "road", "sea"]

CONSIGNMENT_INPUT_TRANSPORT_MODE_VALUES: set[ConsignmentInputTransportMode] = {
    "air",
    "road",
    "sea",
}


def check_consignment_input_transport_mode(value: str) -> ConsignmentInputTransportMode:
    if value in CONSIGNMENT_INPUT_TRANSPORT_MODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentInputTransportMode, value)
