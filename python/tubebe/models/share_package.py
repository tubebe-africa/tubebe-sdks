# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

SharePackage = Literal[
    "consignment_documents",
    "consignment_live_position",
    "consignment_temperature",
    "consignment_trace",
]

SHARE_PACKAGE_VALUES: set[SharePackage] = {
    "consignment_documents",
    "consignment_live_position",
    "consignment_temperature",
    "consignment_trace",
}


def check_share_package(value: str) -> SharePackage:
    if value in SHARE_PACKAGE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(SharePackage, value)
