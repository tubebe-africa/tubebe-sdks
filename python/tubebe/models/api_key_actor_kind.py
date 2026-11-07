# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ApiKeyActorKind = Literal["developer_portal", "expiry", "member", "tubebe"]

API_KEY_ACTOR_KIND_VALUES: set[ApiKeyActorKind] = {
    "developer_portal",
    "expiry",
    "member",
    "tubebe",
}


def check_api_key_actor_kind(value: str) -> ApiKeyActorKind:
    if value in API_KEY_ACTOR_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ApiKeyActorKind, value)
