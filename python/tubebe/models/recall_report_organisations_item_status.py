# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallReportOrganisationsItemStatus = Literal["acknowledged", "open", "withdrawn"]

RECALL_REPORT_ORGANISATIONS_ITEM_STATUS_VALUES: set[
    RecallReportOrganisationsItemStatus
] = {
    "acknowledged",
    "open",
    "withdrawn",
}


def check_recall_report_organisations_item_status(
    value: str,
) -> RecallReportOrganisationsItemStatus:
    if value in RECALL_REPORT_ORGANISATIONS_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallReportOrganisationsItemStatus, value)
