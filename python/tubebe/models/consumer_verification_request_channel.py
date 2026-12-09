# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsumerVerificationRequestChannel = Literal["qr", "web"]

CONSUMER_VERIFICATION_REQUEST_CHANNEL_VALUES: set[
    ConsumerVerificationRequestChannel
] = {
    "qr",
    "web",
}


def check_consumer_verification_request_channel(
    value: str,
) -> ConsumerVerificationRequestChannel:
    if value in CONSUMER_VERIFICATION_REQUEST_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsumerVerificationRequestChannel, value)
