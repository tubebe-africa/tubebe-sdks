# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OriginProducerType = Literal["company", "group", "individual"]

ORIGIN_PRODUCER_TYPE_VALUES: set[OriginProducerType] = {
    "company",
    "group",
    "individual",
}


def check_origin_producer_type(value: str) -> OriginProducerType:
    if value in ORIGIN_PRODUCER_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OriginProducerType, value)
