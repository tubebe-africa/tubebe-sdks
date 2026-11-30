# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EvidenceRecordType = Literal["delivery", "trace_event", "verification"]

EVIDENCE_RECORD_TYPE_VALUES: set[EvidenceRecordType] = {
    "delivery",
    "trace_event",
    "verification",
}


def check_evidence_record_type(value: str) -> EvidenceRecordType:
    if value in EVIDENCE_RECORD_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EvidenceRecordType, value)
