# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreatePreferredChannel = Literal[
    "email", "phone", "video_call", "whatsapp"
]

PARTNER_APPLICATION_CREATE_PREFERRED_CHANNEL_VALUES: set[
    PartnerApplicationCreatePreferredChannel
] = {
    "email",
    "phone",
    "video_call",
    "whatsapp",
}


def check_partner_application_create_preferred_channel(
    value: str,
) -> PartnerApplicationCreatePreferredChannel:
    if value in PARTNER_APPLICATION_CREATE_PREFERRED_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreatePreferredChannel, value)
