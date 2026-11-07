# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OriginStatus = Literal["active", "inactive"]

ORIGIN_STATUS_VALUES: set[OriginStatus] = {
    "active",
    "inactive",
}


def check_origin_status(value: str) -> OriginStatus:
    if value in ORIGIN_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OriginStatus, value)
