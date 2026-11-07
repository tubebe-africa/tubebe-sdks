# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentDeliveryOutcomeType2Type1 = Literal[
    "completed", "failed", "partially_completed"
]

SHIPMENT_DELIVERY_OUTCOME_TYPE_2_TYPE_1_VALUES: set[
    ShipmentDeliveryOutcomeType2Type1
] = {
    "completed",
    "failed",
    "partially_completed",
}


def check_shipment_delivery_outcome_type_2_type_1(
    value: str,
) -> ShipmentDeliveryOutcomeType2Type1:
    if value in SHIPMENT_DELIVERY_OUTCOME_TYPE_2_TYPE_1_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentDeliveryOutcomeType2Type1, value)
