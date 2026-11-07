# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateSource = Literal["api", "developer_portal", "other", "website"]

PARTNER_APPLICATION_CREATE_SOURCE_VALUES: set[PartnerApplicationCreateSource] = {
    "api",
    "developer_portal",
    "other",
    "website",
}


def check_partner_application_create_source(
    value: str,
) -> PartnerApplicationCreateSource:
    if value in PARTNER_APPLICATION_CREATE_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateSource, value)
