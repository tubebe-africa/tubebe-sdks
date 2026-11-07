# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PaymentTimelineEntryKind = Literal[
    "allocation",
    "evidence_recorded",
    "exception",
    "initiation",
    "inquiry_exhausted",
    "instruction_issued",
    "recheck_attempted",
    "review_resolved",
    "status_changed",
]

PAYMENT_TIMELINE_ENTRY_KIND_VALUES: set[PaymentTimelineEntryKind] = {
    "allocation",
    "evidence_recorded",
    "exception",
    "initiation",
    "inquiry_exhausted",
    "instruction_issued",
    "recheck_attempted",
    "review_resolved",
    "status_changed",
}


def check_payment_timeline_entry_kind(value: str) -> PaymentTimelineEntryKind:
    if value in PAYMENT_TIMELINE_ENTRY_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PaymentTimelineEntryKind, value)
