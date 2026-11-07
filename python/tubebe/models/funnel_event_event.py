# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FunnelEventEvent = Literal[
    "application_started",
    "recommendation_shown",
    "role_selected",
    "started",
    "step_completed",
    "submitted",
    "track_selected",
    "viewed",
]

FUNNEL_EVENT_EVENT_VALUES: set[FunnelEventEvent] = {
    "application_started",
    "recommendation_shown",
    "role_selected",
    "started",
    "step_completed",
    "submitted",
    "track_selected",
    "viewed",
}


def check_funnel_event_event(value: str) -> FunnelEventEvent:
    if value in FUNNEL_EVENT_EVENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FunnelEventEvent, value)
