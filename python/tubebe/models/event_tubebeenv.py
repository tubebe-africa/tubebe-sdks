# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EventTubebeenv = Literal["production", "sandbox"]

EVENT_TUBEBEENV_VALUES: set[EventTubebeenv] = {
    "production",
    "sandbox",
}


def check_event_tubebeenv(value: str) -> EventTubebeenv:
    if value in EVENT_TUBEBEENV_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EventTubebeenv, value)
