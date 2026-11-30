# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

DeliveryPriceLineComponent = Literal[
    "base_fee",
    "distance",
    "extra_drops",
    "fuel_adjustment",
    "minimum_charge",
    "night_surcharge",
    "rounding",
    "time",
    "volume",
    "volume_above_threshold",
    "waiting",
    "weekend_surcharge",
    "weight",
    "weight_above_threshold",
]

DELIVERY_PRICE_LINE_COMPONENT_VALUES: set[DeliveryPriceLineComponent] = {
    "base_fee",
    "distance",
    "extra_drops",
    "fuel_adjustment",
    "minimum_charge",
    "night_surcharge",
    "rounding",
    "time",
    "volume",
    "volume_above_threshold",
    "waiting",
    "weekend_surcharge",
    "weight",
    "weight_above_threshold",
}


def check_delivery_price_line_component(value: str) -> DeliveryPriceLineComponent:
    if value in DELIVERY_PRICE_LINE_COMPONENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(DeliveryPriceLineComponent, value)
