# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkIntegrationMethod = Literal["api", "csv", "edi", "unknown"]

NETWORK_INTEGRATION_METHOD_VALUES: set[NetworkIntegrationMethod] = {
    "api",
    "csv",
    "edi",
    "unknown",
}


def check_network_integration_method(value: str) -> NetworkIntegrationMethod:
    if value in NETWORK_INTEGRATION_METHOD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkIntegrationMethod, value)
