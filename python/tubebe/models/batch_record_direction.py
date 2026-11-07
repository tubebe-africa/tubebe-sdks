# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BatchRecordDirection = Literal["in", "none", "out"]

BATCH_RECORD_DIRECTION_VALUES: set[BatchRecordDirection] = {
    "in",
    "none",
    "out",
}


def check_batch_record_direction(value: str) -> BatchRecordDirection:
    if value in BATCH_RECORD_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BatchRecordDirection, value)
