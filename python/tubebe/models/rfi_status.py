# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RfiStatus = Literal[
    "accepted",
    "declined",
    "draft",
    "expired",
    "in_progress",
    "opened",
    "quote_sent",
    "quoted",
    "revoked",
    "sent",
    "submitted",
]

RFI_STATUS_VALUES: set[RfiStatus] = {
    "accepted",
    "declined",
    "draft",
    "expired",
    "in_progress",
    "opened",
    "quote_sent",
    "quoted",
    "revoked",
    "sent",
    "submitted",
}


def check_rfi_status(value: str) -> RfiStatus:
    if value in RFI_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RfiStatus, value)
