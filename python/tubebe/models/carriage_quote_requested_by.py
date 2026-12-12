# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CarriageQuoteRequestedBy = Literal["carrier", "shipper"]

CARRIAGE_QUOTE_REQUESTED_BY_VALUES: set[CarriageQuoteRequestedBy] = {
    "carrier",
    "shipper",
}


def check_carriage_quote_requested_by(value: str) -> CarriageQuoteRequestedBy:
    if value in CARRIAGE_QUOTE_REQUESTED_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CarriageQuoteRequestedBy, value)
