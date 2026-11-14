# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ProductGS1Status = Literal["outside_verified_prefix", "unverified", "verified"]

PRODUCT_GS1_STATUS_VALUES: set[ProductGS1Status] = {
    "outside_verified_prefix",
    "unverified",
    "verified",
}


def check_product_gs1_status(value: str) -> ProductGS1Status:
    if value in PRODUCT_GS1_STATUS_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ProductGS1Status, value)
