# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallReportStatus = Literal["active", "withdrawn"]

RECALL_REPORT_STATUS_VALUES: set[RecallReportStatus] = {
    "active",
    "withdrawn",
}


def check_recall_report_status(value: str) -> RecallReportStatus:
    if value in RECALL_REPORT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallReportStatus, value)
