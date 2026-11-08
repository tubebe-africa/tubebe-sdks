# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConnectorDocumentRolesItem = Literal["buyer", "carrier", "supplier"]

CONNECTOR_DOCUMENT_ROLES_ITEM_VALUES: set[ConnectorDocumentRolesItem] = {
    "buyer",
    "carrier",
    "supplier",
}


def check_connector_document_roles_item(value: str) -> ConnectorDocumentRolesItem:
    if value in CONNECTOR_DOCUMENT_ROLES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConnectorDocumentRolesItem, value)
