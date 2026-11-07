# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BatchRecordKind = Literal[
    "commissioning", "delivery_line", "shipment_line", "stock_movement"
]

BATCH_RECORD_KIND_VALUES: set[BatchRecordKind] = {
    "commissioning",
    "delivery_line",
    "shipment_line",
    "stock_movement",
}


def check_batch_record_kind(value: str) -> BatchRecordKind:
    if value in BATCH_RECORD_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BatchRecordKind, value)
