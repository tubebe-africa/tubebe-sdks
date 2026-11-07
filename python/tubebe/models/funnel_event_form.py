# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FunnelEventForm = Literal["network_join", "partner_application"]

FUNNEL_EVENT_FORM_VALUES: set[FunnelEventForm] = {
    "network_join",
    "partner_application",
}


def check_funnel_event_form(value: str) -> FunnelEventForm:
    if value in FUNNEL_EVENT_FORM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FunnelEventForm, value)
