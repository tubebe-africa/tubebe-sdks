# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListIntegrationMessagesState = Literal[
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

LIST_INTEGRATION_MESSAGES_STATE_VALUES: set[ListIntegrationMessagesState] = {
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


def check_list_integration_messages_state(value: str) -> ListIntegrationMessagesState:
    if value in LIST_INTEGRATION_MESSAGES_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListIntegrationMessagesState, value)
