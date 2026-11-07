# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

MemberStatus = Literal["active", "removed"]

MEMBER_STATUS_VALUES: set[MemberStatus] = {
    "active",
    "removed",
}


def check_member_status(value: str) -> MemberStatus:
    if value in MEMBER_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(MemberStatus, value)
