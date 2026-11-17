# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ChannelLinkCodeProvider = Literal["telegram", "whatsapp"]

CHANNEL_LINK_CODE_PROVIDER_VALUES: set[ChannelLinkCodeProvider] = {
    "telegram",
    "whatsapp",
}


def check_channel_link_code_provider(value: str) -> ChannelLinkCodeProvider:
    if value in CHANNEL_LINK_CODE_PROVIDER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ChannelLinkCodeProvider, value)
