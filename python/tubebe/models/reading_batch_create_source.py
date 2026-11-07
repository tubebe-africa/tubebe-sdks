# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ReadingBatchCreateSource = Literal["api", "manual"]

READING_BATCH_CREATE_SOURCE_VALUES: set[ReadingBatchCreateSource] = {
    "api",
    "manual",
}


def check_reading_batch_create_source(value: str) -> ReadingBatchCreateSource:
    if value in READING_BATCH_CREATE_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ReadingBatchCreateSource, value)
