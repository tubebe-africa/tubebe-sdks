# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PricingBasis = Literal["free", "one_time", "request_quote", "subscription", "usage"]

PRICING_BASIS_VALUES: set[PricingBasis] = {
    "free",
    "one_time",
    "request_quote",
    "subscription",
    "usage",
}


def check_pricing_basis(value: str) -> PricingBasis:
    if value in PRICING_BASIS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PricingBasis, value)
