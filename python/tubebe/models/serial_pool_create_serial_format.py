# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SerialPoolCreateSerialFormat = Literal["alphanumeric", "numeric"]

SERIAL_POOL_CREATE_SERIAL_FORMAT_VALUES: set[SerialPoolCreateSerialFormat] = {
    "alphanumeric",
    "numeric",
}


def check_serial_pool_create_serial_format(value: str) -> SerialPoolCreateSerialFormat:
    if value in SERIAL_POOL_CREATE_SERIAL_FORMAT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SerialPoolCreateSerialFormat, value)
