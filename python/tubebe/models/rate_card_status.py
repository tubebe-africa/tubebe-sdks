# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

RateCardStatus = Literal["active", "archived"]

RATE_CARD_STATUS_VALUES: set[RateCardStatus] = {
    "active",
    "archived",
}


def check_rate_card_status(value: str) -> RateCardStatus:
    if value in RATE_CARD_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(RateCardStatus, value)
