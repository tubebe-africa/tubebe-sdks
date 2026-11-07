# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingVisibility = Literal[
    "archived", "delisted", "published", "suspended", "unpublished"
]

LISTING_VISIBILITY_VALUES: set[ListingVisibility] = {
    "archived",
    "delisted",
    "published",
    "suspended",
    "unpublished",
}


def check_listing_visibility(value: str) -> ListingVisibility:
    if value in LISTING_VISIBILITY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingVisibility, value)
