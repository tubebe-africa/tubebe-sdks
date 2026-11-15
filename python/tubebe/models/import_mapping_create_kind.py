# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ImportMappingCreateKind = Literal["offers", "orders", "products", "stock"]

IMPORT_MAPPING_CREATE_KIND_VALUES: set[ImportMappingCreateKind] = {
    "offers",
    "orders",
    "products",
    "stock",
}


def check_import_mapping_create_kind(value: str) -> ImportMappingCreateKind:
    if value in IMPORT_MAPPING_CREATE_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ImportMappingCreateKind, value)
