# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DirectoryListingCertificationStatus = Literal["certified"]

DIRECTORY_LISTING_CERTIFICATION_STATUS_VALUES: set[
    DirectoryListingCertificationStatus
] = {
    "certified",
}


def check_directory_listing_certification_status(
    value: str,
) -> DirectoryListingCertificationStatus:
    if value in DIRECTORY_LISTING_CERTIFICATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DirectoryListingCertificationStatus, value)
