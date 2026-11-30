# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RateCardUpdateStatus = Literal["active", "archived"]

RATE_CARD_UPDATE_STATUS_VALUES: set[RateCardUpdateStatus] = {
    "active",
    "archived",
}


def check_rate_card_update_status(value: str) -> RateCardUpdateStatus:
    if value in RATE_CARD_UPDATE_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RateCardUpdateStatus, value)
