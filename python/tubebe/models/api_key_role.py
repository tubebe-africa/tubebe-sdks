# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApiKeyRole = Literal["dispatch", "finance", "orders", "viewer"]

API_KEY_ROLE_VALUES: set[ApiKeyRole] = {
    "dispatch",
    "finance",
    "orders",
    "viewer",
}


def check_api_key_role(value: str) -> ApiKeyRole:
    if value in API_KEY_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApiKeyRole, value)
