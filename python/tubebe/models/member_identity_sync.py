# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

MemberIdentitySync = Literal["done", "pending"]

MEMBER_IDENTITY_SYNC_VALUES: set[MemberIdentitySync] = {
    "done",
    "pending",
}


def check_member_identity_sync(value: str) -> MemberIdentitySync:
    if value in MEMBER_IDENTITY_SYNC_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(MemberIdentitySync, value)
