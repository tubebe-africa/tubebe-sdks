# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListCustomFieldsObject = Literal["invoice", "location", "order", "product", "shipment"]

LIST_CUSTOM_FIELDS_OBJECT_VALUES: set[ListCustomFieldsObject] = {
    "invoice",
    "location",
    "order",
    "product",
    "shipment",
}


def check_list_custom_fields_object(value: str) -> ListCustomFieldsObject:
    if value in LIST_CUSTOM_FIELDS_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListCustomFieldsObject, value)
