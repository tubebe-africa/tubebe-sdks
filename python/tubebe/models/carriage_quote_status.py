# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CarriageQuoteStatus = Literal[
    "accepted", "declined", "expired", "requested", "sent", "superseded", "withdrawn"
]

CARRIAGE_QUOTE_STATUS_VALUES: set[CarriageQuoteStatus] = {
    "accepted",
    "declined",
    "expired",
    "requested",
    "sent",
    "superseded",
    "withdrawn",
}


def check_carriage_quote_status(value: str) -> CarriageQuoteStatus:
    if value in CARRIAGE_QUOTE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CarriageQuoteStatus, value)
