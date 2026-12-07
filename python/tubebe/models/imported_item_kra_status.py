# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ImportedItemKraStatus = Literal["approved", "cancelled", "unsent", "waiting"]

IMPORTED_ITEM_KRA_STATUS_VALUES: set[ImportedItemKraStatus] = {
    "approved",
    "cancelled",
    "unsent",
    "waiting",
}


def check_imported_item_kra_status(value: str) -> ImportedItemKraStatus:
    if value in IMPORTED_ITEM_KRA_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ImportedItemKraStatus, value)
