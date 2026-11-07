# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateCommercialInterestItem = Literal[
    "directory_listing",
    "implementation_fee",
    "referral",
    "revenue_share",
    "undecided",
    "wholesale_resale",
]

PARTNER_APPLICATION_CREATE_COMMERCIAL_INTEREST_ITEM_VALUES: set[
    PartnerApplicationCreateCommercialInterestItem
] = {
    "directory_listing",
    "implementation_fee",
    "referral",
    "revenue_share",
    "undecided",
    "wholesale_resale",
}


def check_partner_application_create_commercial_interest_item(
    value: str,
) -> PartnerApplicationCreateCommercialInterestItem:
    if value in PARTNER_APPLICATION_CREATE_COMMERCIAL_INTEREST_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateCommercialInterestItem, value)
