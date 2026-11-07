# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

IntegratorOfRecord = Literal["namiri_digitax", "tubebe"]

INTEGRATOR_OF_RECORD_VALUES: set[IntegratorOfRecord] = {
    "namiri_digitax",
    "tubebe",
}


def check_integrator_of_record(value: str) -> IntegratorOfRecord:
    if value in INTEGRATOR_OF_RECORD_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(IntegratorOfRecord, value)
