# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

EtimsItemObject = Literal["etims_item"]

ETIMS_ITEM_OBJECT_VALUES: set[EtimsItemObject] = {
    "etims_item",
}


def check_etims_item_object(value: str) -> EtimsItemObject:
    if value in ETIMS_ITEM_OBJECT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(EtimsItemObject, value)
