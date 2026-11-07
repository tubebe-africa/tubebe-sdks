# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingType = Literal[
    "connector",
    "hardware",
    "implementation_service",
    "managed_service",
    "saas_app",
    "template",
]

LISTING_TYPE_VALUES: set[ListingType] = {
    "connector",
    "hardware",
    "implementation_service",
    "managed_service",
    "saas_app",
    "template",
}


def check_listing_type(value: str) -> ListingType:
    if value in LISTING_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingType, value)
