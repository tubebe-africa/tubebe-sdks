# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProjectBriefConsentSharesItem = Literal["brief", "contact", "organisation_name"]

PROJECT_BRIEF_CONSENT_SHARES_ITEM_VALUES: set[ProjectBriefConsentSharesItem] = {
    "brief",
    "contact",
    "organisation_name",
}


def check_project_brief_consent_shares_item(
    value: str,
) -> ProjectBriefConsentSharesItem:
    if value in PROJECT_BRIEF_CONSENT_SHARES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProjectBriefConsentSharesItem, value)
