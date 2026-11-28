# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

TrackingETABasis = Literal["carrier", "live"]

TRACKING_ETA_BASIS_VALUES: set[TrackingETABasis] = {
    "carrier",
    "live",
}


def check_tracking_eta_basis(value: str) -> TrackingETABasis:
    if value in TRACKING_ETA_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(TrackingETABasis, value)
