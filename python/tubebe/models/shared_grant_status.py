# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedGrantStatus = Literal["active", "expired", "revoked", "suspended"]

SHARED_GRANT_STATUS_VALUES: set[SharedGrantStatus] = {
    "active",
    "expired",
    "revoked",
    "suspended",
}


def check_shared_grant_status(value: str) -> SharedGrantStatus:
    if value in SHARED_GRANT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedGrantStatus, value)
