# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

HandlingUnit2ContentsItemKind = Literal["sgtin", "sscc"]

HANDLING_UNIT_2_CONTENTS_ITEM_KIND_VALUES: set[HandlingUnit2ContentsItemKind] = {
    "sgtin",
    "sscc",
}


def check_handling_unit_2_contents_item_kind(
    value: str,
) -> HandlingUnit2ContentsItemKind:
    if value in HANDLING_UNIT_2_CONTENTS_ITEM_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(HandlingUnit2ContentsItemKind, value)
