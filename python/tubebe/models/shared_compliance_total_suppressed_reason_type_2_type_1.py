# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedComplianceTotalSuppressedReasonType2Type1 = Literal[
    "fewer_than_5_participants",
    "no_trades",
    "one_participant_above_50_percent",
    "top_two_above_75_percent",
]

SHARED_COMPLIANCE_TOTAL_SUPPRESSED_REASON_TYPE_2_TYPE_1_VALUES: set[
    SharedComplianceTotalSuppressedReasonType2Type1
] = {
    "fewer_than_5_participants",
    "no_trades",
    "one_participant_above_50_percent",
    "top_two_above_75_percent",
}


def check_shared_compliance_total_suppressed_reason_type_2_type_1(
    value: str,
) -> SharedComplianceTotalSuppressedReasonType2Type1:
    if value in SHARED_COMPLIANCE_TOTAL_SUPPRESSED_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedComplianceTotalSuppressedReasonType2Type1, value)
