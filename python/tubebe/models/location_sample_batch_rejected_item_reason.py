# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LocationSampleBatchRejectedItemReason = Literal[
    "accuracy_too_low", "before_session", "in_the_future", "too_frequent"
]

LOCATION_SAMPLE_BATCH_REJECTED_ITEM_REASON_VALUES: set[
    LocationSampleBatchRejectedItemReason
] = {
    "accuracy_too_low",
    "before_session",
    "in_the_future",
    "too_frequent",
}


def check_location_sample_batch_rejected_item_reason(
    value: str,
) -> LocationSampleBatchRejectedItemReason:
    if value in LOCATION_SAMPLE_BATCH_REJECTED_ITEM_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LocationSampleBatchRejectedItemReason, value)
