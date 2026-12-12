# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListCarriageQuotesRole = Literal["carrier", "shipper"]

LIST_CARRIAGE_QUOTES_ROLE_VALUES: set[ListCarriageQuotesRole] = {
    "carrier",
    "shipper",
}


def check_list_carriage_quotes_role(value: str) -> ListCarriageQuotesRole:
    if value in LIST_CARRIAGE_QUOTES_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListCarriageQuotesRole, value)
