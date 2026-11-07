# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OfferStatus = Literal["active", "expired", "withdrawn"]

OFFER_STATUS_VALUES: set[OfferStatus] = {
    "active",
    "expired",
    "withdrawn",
}


def check_offer_status(value: str) -> OfferStatus:
    if value in OFFER_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OfferStatus, value)
