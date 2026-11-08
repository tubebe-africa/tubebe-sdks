# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorDocumentDirection = Literal["inbound", "outbound"]

CONNECTOR_DOCUMENT_DIRECTION_VALUES: set[ConnectorDocumentDirection] = {
    "inbound",
    "outbound",
}


def check_connector_document_direction(value: str) -> ConnectorDocumentDirection:
    if value in CONNECTOR_DOCUMENT_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorDocumentDirection, value)
