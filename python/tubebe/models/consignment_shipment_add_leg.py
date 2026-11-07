# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentShipmentAddLeg = Literal["first_mile", "other", "to_pack_house", "to_port"]

CONSIGNMENT_SHIPMENT_ADD_LEG_VALUES: set[ConsignmentShipmentAddLeg] = {
    "first_mile",
    "other",
    "to_pack_house",
    "to_port",
}


def check_consignment_shipment_add_leg(value: str) -> ConsignmentShipmentAddLeg:
    if value in CONSIGNMENT_SHIPMENT_ADD_LEG_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentShipmentAddLeg, value)
