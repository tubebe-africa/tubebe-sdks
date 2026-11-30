# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListRateCardsStatus = Literal["active", "archived"]

LIST_RATE_CARDS_STATUS_VALUES: set[ListRateCardsStatus] = {
    "active",
    "archived",
}


def check_list_rate_cards_status(value: str) -> ListRateCardsStatus:
    if value in LIST_RATE_CARDS_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListRateCardsStatus, value)
