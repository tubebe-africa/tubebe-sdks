# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListConsentGrantsStatus = Literal["active", "expired", "revoked"]

LIST_CONSENT_GRANTS_STATUS_VALUES: set[ListConsentGrantsStatus] = {
    "active",
    "expired",
    "revoked",
}


def check_list_consent_grants_status(value: str) -> ListConsentGrantsStatus:
    if value in LIST_CONSENT_GRANTS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListConsentGrantsStatus, value)
