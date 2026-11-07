# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListStockReservationsStatus = Literal["active", "expired", "fulfilled", "released"]

LIST_STOCK_RESERVATIONS_STATUS_VALUES: set[ListStockReservationsStatus] = {
    "active",
    "expired",
    "fulfilled",
    "released",
}


def check_list_stock_reservations_status(value: str) -> ListStockReservationsStatus:
    if value in LIST_STOCK_RESERVATIONS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListStockReservationsStatus, value)
