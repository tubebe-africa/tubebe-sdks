# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

QuoteLinkStatus = Literal["accepted", "declined", "expired", "sent"]

QUOTE_LINK_STATUS_VALUES: set[QuoteLinkStatus] = {
    "accepted",
    "declined",
    "expired",
    "sent",
}


def check_quote_link_status(value: str) -> QuoteLinkStatus:
    if value in QUOTE_LINK_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(QuoteLinkStatus, value)
