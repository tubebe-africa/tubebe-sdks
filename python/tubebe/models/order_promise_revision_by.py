# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OrderPromiseRevisionBy = Literal["supplier"]

ORDER_PROMISE_REVISION_BY_VALUES: set[OrderPromiseRevisionBy] = {
    "supplier",
}


def check_order_promise_revision_by(value: str) -> OrderPromiseRevisionBy:
    if value in ORDER_PROMISE_REVISION_BY_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OrderPromiseRevisionBy, value)
