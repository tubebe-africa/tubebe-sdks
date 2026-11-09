# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegrationMessageState = Literal[
    "applied",
    "dead_lettered",
    "delivered",
    "failed",
    "mapped",
    "parsed",
    "received",
    "replay_requested",
    "skipped",
]

INTEGRATION_MESSAGE_STATE_VALUES: set[IntegrationMessageState] = {
    "applied",
    "dead_lettered",
    "delivered",
    "failed",
    "mapped",
    "parsed",
    "received",
    "replay_requested",
    "skipped",
}


def check_integration_message_state(value: str) -> IntegrationMessageState:
    if value in INTEGRATION_MESSAGE_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegrationMessageState, value)
