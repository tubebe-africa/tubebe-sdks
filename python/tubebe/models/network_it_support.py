# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

NetworkITSupport = Literal["no", "unsure", "yes"]

NETWORK_IT_SUPPORT_VALUES: set[NetworkITSupport] = {
    "no",
    "unsure",
    "yes",
}


def check_network_it_support(value: str) -> NetworkITSupport:
    if value in NETWORK_IT_SUPPORT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(NetworkITSupport, value)
