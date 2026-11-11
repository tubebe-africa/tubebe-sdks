# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorSupportImplementation = Literal["partner_assisted", "self_service"]

CONNECTOR_SUPPORT_IMPLEMENTATION_VALUES: set[ConnectorSupportImplementation] = {
    "partner_assisted",
    "self_service",
}


def check_connector_support_implementation(
    value: str,
) -> ConnectorSupportImplementation:
    if value in CONNECTOR_SUPPORT_IMPLEMENTATION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorSupportImplementation, value)
