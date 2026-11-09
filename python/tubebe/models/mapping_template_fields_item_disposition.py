# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

MappingTemplateFieldsItemDisposition = Literal[
    "computed", "defaulted", "mapped", "unsupported"
]

MAPPING_TEMPLATE_FIELDS_ITEM_DISPOSITION_VALUES: set[
    MappingTemplateFieldsItemDisposition
] = {
    "computed",
    "defaulted",
    "mapped",
    "unsupported",
}


def check_mapping_template_fields_item_disposition(
    value: str,
) -> MappingTemplateFieldsItemDisposition:
    if value in MAPPING_TEMPLATE_FIELDS_ITEM_DISPOSITION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(MappingTemplateFieldsItemDisposition, value)
