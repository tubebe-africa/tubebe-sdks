# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvitationStatus = Literal["accepted", "expired", "pending", "revoked"]

INVITATION_STATUS_VALUES: set[InvitationStatus] = {
    "accepted",
    "expired",
    "pending",
    "revoked",
}


def check_invitation_status(value: str) -> InvitationStatus:
    if value in INVITATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvitationStatus, value)
