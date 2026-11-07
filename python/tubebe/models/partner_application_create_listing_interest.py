# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateListingInterest = Literal["no", "not_sure", "yes"]

PARTNER_APPLICATION_CREATE_LISTING_INTEREST_VALUES: set[
    PartnerApplicationCreateListingInterest
] = {
    "no",
    "not_sure",
    "yes",
}


def check_partner_application_create_listing_interest(
    value: str,
) -> PartnerApplicationCreateListingInterest:
    if value in PARTNER_APPLICATION_CREATE_LISTING_INTEREST_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateListingInterest, value)
