# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

StockReservationCreateChannel = Literal[
    "order", "other", "pos", "storefront", "whatsapp"
]

STOCK_RESERVATION_CREATE_CHANNEL_VALUES: set[StockReservationCreateChannel] = {
    "order",
    "other",
    "pos",
    "storefront",
    "whatsapp",
}


def check_stock_reservation_create_channel(value: str) -> StockReservationCreateChannel:
    if value in STOCK_RESERVATION_CREATE_CHANNEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(StockReservationCreateChannel, value)
