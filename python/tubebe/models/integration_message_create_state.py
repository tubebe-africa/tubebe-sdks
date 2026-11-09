# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageCreateState = Literal[
    "applied", "delivered", "failed", "mapped", "parsed", "received", "skipped"
]

INTEGRATION_MESSAGE_CREATE_STATE_VALUES: set[IntegrationMessageCreateState] = {
    "applied",
    "delivered",
    "failed",
    "mapped",
    "parsed",
    "received",
    "skipped",
}


def check_integration_message_create_state(value: str) -> IntegrationMessageCreateState:
    if value in INTEGRATION_MESSAGE_CREATE_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageCreateState, value)
