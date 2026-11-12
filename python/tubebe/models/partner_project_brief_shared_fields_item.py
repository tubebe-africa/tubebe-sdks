# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProjectBriefSharedFieldsItem = Literal["brief", "contact", "organisation_name"]

PARTNER_PROJECT_BRIEF_SHARED_FIELDS_ITEM_VALUES: set[
    PartnerProjectBriefSharedFieldsItem
] = {
    "brief",
    "contact",
    "organisation_name",
}


def check_partner_project_brief_shared_fields_item(
    value: str,
) -> PartnerProjectBriefSharedFieldsItem:
    if value in PARTNER_PROJECT_BRIEF_SHARED_FIELDS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProjectBriefSharedFieldsItem, value)
