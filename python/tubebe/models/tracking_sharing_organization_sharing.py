# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingSharingOrganizationSharing = Literal["off", "on"]

TRACKING_SHARING_ORGANIZATION_SHARING_VALUES: set[
    TrackingSharingOrganizationSharing
] = {
    "off",
    "on",
}


def check_tracking_sharing_organization_sharing(
    value: str,
) -> TrackingSharingOrganizationSharing:
    if value in TRACKING_SHARING_ORGANIZATION_SHARING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingSharingOrganizationSharing, value)
