# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

InvitationEmailDeliveryStatus = Literal["failed", "not_configured", "sent"]

INVITATION_EMAIL_DELIVERY_STATUS_VALUES: set[InvitationEmailDeliveryStatus] = {
    "failed",
    "not_configured",
    "sent",
}


def check_invitation_email_delivery_status(value: str) -> InvitationEmailDeliveryStatus:
    if value in INVITATION_EMAIL_DELIVERY_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(InvitationEmailDeliveryStatus, value)
