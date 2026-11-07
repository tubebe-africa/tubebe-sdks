# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListInvitationsStatus = Literal["accepted", "expired", "pending", "revoked"]

LIST_INVITATIONS_STATUS_VALUES: set[ListInvitationsStatus] = {
    "accepted",
    "expired",
    "pending",
    "revoked",
}


def check_list_invitations_status(value: str) -> ListInvitationsStatus:
    if value in LIST_INVITATIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListInvitationsStatus, value)
