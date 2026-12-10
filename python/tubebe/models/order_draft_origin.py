# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderDraftOrigin = Literal["api", "workspace"]

ORDER_DRAFT_ORIGIN_VALUES: set[OrderDraftOrigin] = {
    "api",
    "workspace",
}


def check_order_draft_origin(value: str) -> OrderDraftOrigin:
    if value in ORDER_DRAFT_ORIGIN_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderDraftOrigin, value)
