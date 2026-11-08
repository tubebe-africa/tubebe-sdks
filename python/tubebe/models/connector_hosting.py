# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorHosting = Literal[
    "customer_installed",
    "edge_agent",
    "integration_platform",
    "partner_hosted",
    "tubebe_hosted",
]

CONNECTOR_HOSTING_VALUES: set[ConnectorHosting] = {
    "customer_installed",
    "edge_agent",
    "integration_platform",
    "partner_hosted",
    "tubebe_hosted",
}


def check_connector_hosting(value: str) -> ConnectorHosting:
    if value in CONNECTOR_HOSTING_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorHosting, value)
