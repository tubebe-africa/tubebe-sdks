# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

BatchProblemReportStatus = Literal["dismissed", "open", "recalled"]

BATCH_PROBLEM_REPORT_STATUS_VALUES: set[BatchProblemReportStatus] = {
    "dismissed",
    "open",
    "recalled",
}


def check_batch_problem_report_status(value: str) -> BatchProblemReportStatus:
    if value in BATCH_PROBLEM_REPORT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(BatchProblemReportStatus, value)
