# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

OriginInputProducerType = Literal["company", "group", "individual"]

ORIGIN_INPUT_PRODUCER_TYPE_VALUES: set[OriginInputProducerType] = {
    "company",
    "group",
    "individual",
}


def check_origin_input_producer_type(value: str) -> OriginInputProducerType:
    if value in ORIGIN_INPUT_PRODUCER_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(OriginInputProducerType, value)
