# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentSharePositionPrecision = Literal["coarse", "none"]

CONSIGNMENT_SHARE_POSITION_PRECISION_VALUES: set[ConsignmentSharePositionPrecision] = {
    "coarse",
    "none",
}


def check_consignment_share_position_precision(
    value: str,
) -> ConsignmentSharePositionPrecision:
    if value in CONSIGNMENT_SHARE_POSITION_PRECISION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentSharePositionPrecision, value)
