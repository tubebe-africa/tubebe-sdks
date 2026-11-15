# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListImportMappingsKind = Literal["offers", "orders", "products", "stock"]

LIST_IMPORT_MAPPINGS_KIND_VALUES: set[ListImportMappingsKind] = {
    "offers",
    "orders",
    "products",
    "stock",
}


def check_list_import_mappings_kind(value: str) -> ListImportMappingsKind:
    if value in LIST_IMPORT_MAPPINGS_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListImportMappingsKind, value)
