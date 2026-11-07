# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TraceEventCorrectionReasonType2Type1 = Literal["did_not_occur", "incorrect_data"]

TRACE_EVENT_CORRECTION_REASON_TYPE_2_TYPE_1_VALUES: set[
    TraceEventCorrectionReasonType2Type1
] = {
    "did_not_occur",
    "incorrect_data",
}


def check_trace_event_correction_reason_type_2_type_1(
    value: str,
) -> TraceEventCorrectionReasonType2Type1:
    if value in TRACE_EVENT_CORRECTION_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TraceEventCorrectionReasonType2Type1, value)
