# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CustomFieldDefinitionCreateObject = Literal[
    "invoice", "location", "order", "product", "shipment"
]

CUSTOM_FIELD_DEFINITION_CREATE_OBJECT_VALUES: set[CustomFieldDefinitionCreateObject] = {
    "invoice",
    "location",
    "order",
    "product",
    "shipment",
}


def check_custom_field_definition_create_object(
    value: str,
) -> CustomFieldDefinitionCreateObject:
    if value in CUSTOM_FIELD_DEFINITION_CREATE_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CustomFieldDefinitionCreateObject, value)
