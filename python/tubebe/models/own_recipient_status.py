# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OwnRecipientStatus = Literal["active", "suspended", "withdrawn"]

OWN_RECIPIENT_STATUS_VALUES: set[OwnRecipientStatus] = {
    "active",
    "suspended",
    "withdrawn",
}


def check_own_recipient_status(value: str) -> OwnRecipientStatus:
    if value in OWN_RECIPIENT_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OwnRecipientStatus, value)
