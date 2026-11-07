# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

CustomFieldDefinitionCreateType = Literal["boolean", "date", "enum", "number", "text"]

CUSTOM_FIELD_DEFINITION_CREATE_TYPE_VALUES: set[CustomFieldDefinitionCreateType] = {
    "boolean",
    "date",
    "enum",
    "number",
    "text",
}


def check_custom_field_definition_create_type(
    value: str,
) -> CustomFieldDefinitionCreateType:
    if value in CUSTOM_FIELD_DEFINITION_CREATE_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(CustomFieldDefinitionCreateType, value)
