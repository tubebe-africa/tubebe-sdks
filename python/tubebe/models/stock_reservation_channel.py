# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReservationChannel = Literal["order", "other", "pos", "storefront", "whatsapp"]

STOCK_RESERVATION_CHANNEL_VALUES: set[StockReservationChannel] = {
    "order",
    "other",
    "pos",
    "storefront",
    "whatsapp",
}


def check_stock_reservation_channel(value: str) -> StockReservationChannel:
    if value in STOCK_RESERVATION_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReservationChannel, value)
