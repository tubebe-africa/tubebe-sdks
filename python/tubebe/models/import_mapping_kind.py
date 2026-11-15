# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ImportMappingKind = Literal["offers", "orders", "products", "stock"]

IMPORT_MAPPING_KIND_VALUES: set[ImportMappingKind] = {
    "offers",
    "orders",
    "products",
    "stock",
}


def check_import_mapping_kind(value: str) -> ImportMappingKind:
    if value in IMPORT_MAPPING_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ImportMappingKind, value)
