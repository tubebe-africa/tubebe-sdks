# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DirectoryListingListingBasis = Literal["certified_integration", "editorial_review"]

DIRECTORY_LISTING_LISTING_BASIS_VALUES: set[DirectoryListingListingBasis] = {
    "certified_integration",
    "editorial_review",
}


def check_directory_listing_listing_basis(value: str) -> DirectoryListingListingBasis:
    if value in DIRECTORY_LISTING_LISTING_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DirectoryListingListingBasis, value)
