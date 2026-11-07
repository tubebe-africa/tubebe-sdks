# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingSuspensionReasonCode = Literal[
    "legal", "misleading", "partner_request", "policy", "security"
]

LISTING_SUSPENSION_REASON_CODE_VALUES: set[ListingSuspensionReasonCode] = {
    "legal",
    "misleading",
    "partner_request",
    "policy",
    "security",
}


def check_listing_suspension_reason_code(value: str) -> ListingSuspensionReasonCode:
    if value in LISTING_SUSPENSION_REASON_CODE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingSuspensionReasonCode, value)
