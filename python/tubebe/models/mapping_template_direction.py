# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

MappingTemplateDirection = Literal["inbound", "outbound"]

MAPPING_TEMPLATE_DIRECTION_VALUES: set[MappingTemplateDirection] = {
    "inbound",
    "outbound",
}


def check_mapping_template_direction(value: str) -> MappingTemplateDirection:
    if value in MAPPING_TEMPLATE_DIRECTION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(MappingTemplateDirection, value)
