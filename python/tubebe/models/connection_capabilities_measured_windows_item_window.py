# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCapabilitiesMeasuredWindowsItemWindow = Literal["24h", "30d", "7d"]

CONNECTION_CAPABILITIES_MEASURED_WINDOWS_ITEM_WINDOW_VALUES: set[
    ConnectionCapabilitiesMeasuredWindowsItemWindow
] = {
    "24h",
    "30d",
    "7d",
}


def check_connection_capabilities_measured_windows_item_window(
    value: str,
) -> ConnectionCapabilitiesMeasuredWindowsItemWindow:
    if value in CONNECTION_CAPABILITIES_MEASURED_WINDOWS_ITEM_WINDOW_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCapabilitiesMeasuredWindowsItemWindow, value)
