# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SerialPoolSerialFormat = Literal["alphanumeric", "external", "numeric"]

SERIAL_POOL_SERIAL_FORMAT_VALUES: set[SerialPoolSerialFormat] = {
    "alphanumeric",
    "external",
    "numeric",
}


def check_serial_pool_serial_format(value: str) -> SerialPoolSerialFormat:
    if value in SERIAL_POOL_SERIAL_FORMAT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SerialPoolSerialFormat, value)
