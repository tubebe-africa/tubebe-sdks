# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectionCapabilitiesMeasuredSource = Literal["reported_syncs"]

CONNECTION_CAPABILITIES_MEASURED_SOURCE_VALUES: set[
    ConnectionCapabilitiesMeasuredSource
] = {
    "reported_syncs",
}


def check_connection_capabilities_measured_source(
    value: str,
) -> ConnectionCapabilitiesMeasuredSource:
    if value in CONNECTION_CAPABILITIES_MEASURED_SOURCE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectionCapabilitiesMeasuredSource, value)
