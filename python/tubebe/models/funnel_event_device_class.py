# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FunnelEventDeviceClass = Literal["desktop", "mobile", "tablet", "unknown"]

FUNNEL_EVENT_DEVICE_CLASS_VALUES: set[FunnelEventDeviceClass] = {
    "desktop",
    "mobile",
    "tablet",
    "unknown",
}


def check_funnel_event_device_class(value: str) -> FunnelEventDeviceClass:
    if value in FUNNEL_EVENT_DEVICE_CLASS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FunnelEventDeviceClass, value)
