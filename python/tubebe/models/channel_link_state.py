# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ChannelLinkState = Literal["active", "revoked", "suspended"]

CHANNEL_LINK_STATE_VALUES: set[ChannelLinkState] = {
    "active",
    "revoked",
    "suspended",
}


def check_channel_link_state(value: str) -> ChannelLinkState:
    if value in CHANNEL_LINK_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ChannelLinkState, value)
