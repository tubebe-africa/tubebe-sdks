# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ReadingBatchSource = Literal["api", "csv", "device", "manual", "simulator"]

READING_BATCH_SOURCE_VALUES: set[ReadingBatchSource] = {
    "api",
    "csv",
    "device",
    "manual",
    "simulator",
}


def check_reading_batch_source(value: str) -> ReadingBatchSource:
    if value in READING_BATCH_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ReadingBatchSource, value)
