# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

LotTransformationKind = Literal["grade", "merge", "process", "repack", "split"]

LOT_TRANSFORMATION_KIND_VALUES: set[LotTransformationKind] = {
    "grade",
    "merge",
    "process",
    "repack",
    "split",
}


def check_lot_transformation_kind(value: str) -> LotTransformationKind:
    if value in LOT_TRANSFORMATION_KIND_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(LotTransformationKind, value)
