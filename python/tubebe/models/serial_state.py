# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SerialState = Literal["commissioned", "decommissioned", "issued", "voided"]

SERIAL_STATE_VALUES: set[SerialState] = {
    "commissioned",
    "decommissioned",
    "issued",
    "voided",
}


def check_serial_state(value: str) -> SerialState:
    if value in SERIAL_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SerialState, value)
