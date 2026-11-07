# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkContactChannel = Literal["email", "phone", "whatsapp"]

NETWORK_CONTACT_CHANNEL_VALUES: set[NetworkContactChannel] = {
    "email",
    "phone",
    "whatsapp",
}


def check_network_contact_channel(value: str) -> NetworkContactChannel:
    if value in NETWORK_CONTACT_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkContactChannel, value)
