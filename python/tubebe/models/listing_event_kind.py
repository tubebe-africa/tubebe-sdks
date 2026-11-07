# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingEventKind = Literal["listing", "revision", "visibility"]

LISTING_EVENT_KIND_VALUES: set[ListingEventKind] = {
    "listing",
    "revision",
    "visibility",
}


def check_listing_event_kind(value: str) -> ListingEventKind:
    if value in LISTING_EVENT_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingEventKind, value)
