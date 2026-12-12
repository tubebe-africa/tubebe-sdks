# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemBlocker = Literal[
    "item_class_required", "tax_code_required", "unknown_item_type"
]

ETIMS_ITEM_BLOCKER_VALUES: set[EtimsItemBlocker] = {
    "item_class_required",
    "tax_code_required",
    "unknown_item_type",
}


def check_etims_item_blocker(value: str) -> EtimsItemBlocker:
    if value in ETIMS_ITEM_BLOCKER_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemBlocker, value)
