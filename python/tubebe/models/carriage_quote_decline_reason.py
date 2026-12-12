# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CarriageQuoteDeclineReason = Literal[
    "no_longer_needed", "other", "price", "service", "timing"
]

CARRIAGE_QUOTE_DECLINE_REASON_VALUES: set[CarriageQuoteDeclineReason] = {
    "no_longer_needed",
    "other",
    "price",
    "service",
    "timing",
}


def check_carriage_quote_decline_reason(value: str) -> CarriageQuoteDeclineReason:
    if value in CARRIAGE_QUOTE_DECLINE_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CarriageQuoteDeclineReason, value)
