# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingEventActorType = Literal["partner", "staff", "system"]

LISTING_EVENT_ACTOR_TYPE_VALUES: set[ListingEventActorType] = {
    "partner",
    "staff",
    "system",
}


def check_listing_event_actor_type(value: str) -> ListingEventActorType:
    if value in LISTING_EVENT_ACTOR_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingEventActorType, value)
