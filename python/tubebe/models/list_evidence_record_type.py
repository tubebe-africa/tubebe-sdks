# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListEvidenceRecordType = Literal["delivery", "trace_event", "verification"]

LIST_EVIDENCE_RECORD_TYPE_VALUES: set[ListEvidenceRecordType] = {
    "delivery",
    "trace_event",
    "verification",
}


def check_list_evidence_record_type(value: str) -> ListEvidenceRecordType:
    if value in LIST_EVIDENCE_RECORD_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListEvidenceRecordType, value)
