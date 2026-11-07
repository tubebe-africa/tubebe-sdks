# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentShareCreatePositionPrecision = Literal["coarse", "none"]

CONSIGNMENT_SHARE_CREATE_POSITION_PRECISION_VALUES: set[
    ConsignmentShareCreatePositionPrecision
] = {
    "coarse",
    "none",
}


def check_consignment_share_create_position_precision(
    value: str,
) -> ConsignmentShareCreatePositionPrecision:
    if value in CONSIGNMENT_SHARE_CREATE_POSITION_PRECISION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentShareCreatePositionPrecision, value)
