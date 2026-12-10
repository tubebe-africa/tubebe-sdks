# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BatchProblemReportReason = Literal[
    "adverse_reaction",
    "labelling",
    "other",
    "quality_defect",
    "suspected_falsified",
    "temperature_excursion",
]

BATCH_PROBLEM_REPORT_REASON_VALUES: set[BatchProblemReportReason] = {
    "adverse_reaction",
    "labelling",
    "other",
    "quality_defect",
    "suspected_falsified",
    "temperature_excursion",
}


def check_batch_problem_report_reason(value: str) -> BatchProblemReportReason:
    if value in BATCH_PROBLEM_REPORT_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BatchProblemReportReason, value)
