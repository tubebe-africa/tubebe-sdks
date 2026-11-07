# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

FiscalRoute = Literal["digitax", "oscu_direct", "vscu"]

FISCAL_ROUTE_VALUES: set[FiscalRoute] = {
    "digitax",
    "oscu_direct",
    "vscu",
}


def check_fiscal_route(value: str) -> FiscalRoute:
    if value in FISCAL_ROUTE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(FiscalRoute, value)
