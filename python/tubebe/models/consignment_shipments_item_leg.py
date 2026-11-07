# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ConsignmentShipmentsItemLeg = Literal["first_mile", "other", "to_pack_house", "to_port"]

CONSIGNMENT_SHIPMENTS_ITEM_LEG_VALUES: set[ConsignmentShipmentsItemLeg] = {
    "first_mile",
    "other",
    "to_pack_house",
    "to_port",
}


def check_consignment_shipments_item_leg(value: str) -> ConsignmentShipmentsItemLeg:
    if value in CONSIGNMENT_SHIPMENTS_ITEM_LEG_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ConsignmentShipmentsItemLeg, value)
