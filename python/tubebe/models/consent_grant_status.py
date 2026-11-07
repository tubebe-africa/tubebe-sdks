# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsentGrantStatus = Literal["active", "expired", "revoked", "suspended"]

CONSENT_GRANT_STATUS_VALUES: set[ConsentGrantStatus] = {
    "active",
    "expired",
    "revoked",
    "suspended",
}


def check_consent_grant_status(value: str) -> ConsentGrantStatus:
    if value in CONSENT_GRANT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsentGrantStatus, value)
