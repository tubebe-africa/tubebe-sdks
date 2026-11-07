# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ListVerificationsRole = Literal["brand", "verifier"]

LIST_VERIFICATIONS_ROLE_VALUES: set[ListVerificationsRole] = {
    "brand",
    "verifier",
}


def check_list_verifications_role(value: str) -> ListVerificationsRole:
    if value in LIST_VERIFICATIONS_ROLE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ListVerificationsRole, value)
