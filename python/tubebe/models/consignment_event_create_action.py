# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentEventCreateAction = Literal["ADD", "DELETE", "OBSERVE"]

CONSIGNMENT_EVENT_CREATE_ACTION_VALUES: set[ConsignmentEventCreateAction] = {
    "ADD",
    "DELETE",
    "OBSERVE",
}


def check_consignment_event_create_action(value: str) -> ConsignmentEventCreateAction:
    if value in CONSIGNMENT_EVENT_CREATE_ACTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentEventCreateAction, value)
