# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListingPublishAcceptanceMethod = Literal["api", "checkbox+button"]

LISTING_PUBLISH_ACCEPTANCE_METHOD_VALUES: set[ListingPublishAcceptanceMethod] = {
    "api",
    "checkbox+button",
}


def check_listing_publish_acceptance_method(
    value: str,
) -> ListingPublishAcceptanceMethod:
    if value in LISTING_PUBLISH_ACCEPTANCE_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListingPublishAcceptanceMethod, value)
