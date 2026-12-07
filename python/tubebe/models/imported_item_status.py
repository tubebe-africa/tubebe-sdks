# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ImportedItemStatus = Literal["approved", "cancelled", "failed", "pending", "sending"]

IMPORTED_ITEM_STATUS_VALUES: set[ImportedItemStatus] = {
    "approved",
    "cancelled",
    "failed",
    "pending",
    "sending",
}


def check_imported_item_status(value: str) -> ImportedItemStatus:
    if value in IMPORTED_ITEM_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ImportedItemStatus, value)
