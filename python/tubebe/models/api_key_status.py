# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApiKeyStatus = Literal["active", "expiring", "failed", "pending", "revoked"]

API_KEY_STATUS_VALUES: set[ApiKeyStatus] = {
    "active",
    "expiring",
    "failed",
    "pending",
    "revoked",
}


def check_api_key_status(value: str) -> ApiKeyStatus:
    if value in API_KEY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApiKeyStatus, value)
