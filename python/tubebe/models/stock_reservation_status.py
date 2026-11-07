# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReservationStatus = Literal["active", "expired", "fulfilled", "released"]

STOCK_RESERVATION_STATUS_VALUES: set[StockReservationStatus] = {
    "active",
    "expired",
    "fulfilled",
    "released",
}


def check_stock_reservation_status(value: str) -> StockReservationStatus:
    if value in STOCK_RESERVATION_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReservationStatus, value)
