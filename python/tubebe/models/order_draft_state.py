# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderDraftState = Literal["committed", "discarded", "expired", "open"]

ORDER_DRAFT_STATE_VALUES: set[OrderDraftState] = {
    "committed",
    "discarded",
    "expired",
    "open",
}


def check_order_draft_state(value: str) -> OrderDraftState:
    if value in ORDER_DRAFT_STATE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderDraftState, value)
