# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageCreateDirection = Literal["inbound", "outbound"]

INTEGRATION_MESSAGE_CREATE_DIRECTION_VALUES: set[IntegrationMessageCreateDirection] = {
    "inbound",
    "outbound",
}


def check_integration_message_create_direction(
    value: str,
) -> IntegrationMessageCreateDirection:
    if value in INTEGRATION_MESSAGE_CREATE_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageCreateDirection, value)
