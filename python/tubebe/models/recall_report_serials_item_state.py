# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallReportSerialsItemState = Literal[
    "commissioned", "decommissioned", "issued", "voided"
]

RECALL_REPORT_SERIALS_ITEM_STATE_VALUES: set[RecallReportSerialsItemState] = {
    "commissioned",
    "decommissioned",
    "issued",
    "voided",
}


def check_recall_report_serials_item_state(value: str) -> RecallReportSerialsItemState:
    if value in RECALL_REPORT_SERIALS_ITEM_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallReportSerialsItemState, value)
