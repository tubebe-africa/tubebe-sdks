# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ObjectOriginSystemType = Literal["ecommerce", "erp", "other", "pos", "tms", "wms"]

OBJECT_ORIGIN_SYSTEM_TYPE_VALUES: set[ObjectOriginSystemType] = {
    "ecommerce",
    "erp",
    "other",
    "pos",
    "tms",
    "wms",
}


def check_object_origin_system_type(value: str) -> ObjectOriginSystemType:
    if value in OBJECT_ORIGIN_SYSTEM_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ObjectOriginSystemType, value)
