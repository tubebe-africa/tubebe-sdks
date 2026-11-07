# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharedTimelineEntrySource = Literal[
    "cold_chain_alert", "delivery", "lot", "shipment", "trace_event", "transformation"
]

SHARED_TIMELINE_ENTRY_SOURCE_VALUES: set[SharedTimelineEntrySource] = {
    "cold_chain_alert",
    "delivery",
    "lot",
    "shipment",
    "trace_event",
    "transformation",
}


def check_shared_timeline_entry_source(value: str) -> SharedTimelineEntrySource:
    if value in SHARED_TIMELINE_ENTRY_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharedTimelineEntrySource, value)
