# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ETimsStatus = Literal["not_submitted", "pending", "rejected", "validated"]

E_TIMS_STATUS_VALUES: set[ETimsStatus] = {
    "not_submitted",
    "pending",
    "rejected",
    "validated",
}


def check_e_tims_status(value: str) -> ETimsStatus:
    if value in E_TIMS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ETimsStatus, value)
