# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CustomFieldDefinitionObject = Literal[
    "invoice", "location", "order", "product", "shipment"
]

CUSTOM_FIELD_DEFINITION_OBJECT_VALUES: set[CustomFieldDefinitionObject] = {
    "invoice",
    "location",
    "order",
    "product",
    "shipment",
}


def check_custom_field_definition_object(value: str) -> CustomFieldDefinitionObject:
    if value in CUSTOM_FIELD_DEFINITION_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CustomFieldDefinitionObject, value)
