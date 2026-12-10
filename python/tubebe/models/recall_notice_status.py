# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RecallNoticeStatus = Literal["acknowledged", "open", "withdrawn"]

RECALL_NOTICE_STATUS_VALUES: set[RecallNoticeStatus] = {
    "acknowledged",
    "open",
    "withdrawn",
}


def check_recall_notice_status(value: str) -> RecallNoticeStatus:
    if value in RECALL_NOTICE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RecallNoticeStatus, value)
