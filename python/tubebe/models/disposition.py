# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

Disposition = Literal[
    "conformant",
    "container_closed",
    "container_open",
    "damaged",
    "expired",
    "in_progress",
    "in_transit",
    "non_conformant",
    "sellable_accessible",
    "sellable_not_accessible",
    "unknown",
]

DISPOSITION_VALUES: set[Disposition] = {
    "conformant",
    "container_closed",
    "container_open",
    "damaged",
    "expired",
    "in_progress",
    "in_transit",
    "non_conformant",
    "sellable_accessible",
    "sellable_not_accessible",
    "unknown",
}


def check_disposition(value: str) -> Disposition:
    if value in DISPOSITION_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(Disposition, value)
