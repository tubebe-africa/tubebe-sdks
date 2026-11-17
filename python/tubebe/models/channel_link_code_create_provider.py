# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ChannelLinkCodeCreateProvider = Literal["telegram", "whatsapp"]

CHANNEL_LINK_CODE_CREATE_PROVIDER_VALUES: set[ChannelLinkCodeCreateProvider] = {
    "telegram",
    "whatsapp",
}


def check_channel_link_code_create_provider(
    value: str,
) -> ChannelLinkCodeCreateProvider:
    if value in CHANNEL_LINK_CODE_CREATE_PROVIDER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ChannelLinkCodeCreateProvider, value)
