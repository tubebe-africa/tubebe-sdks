# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

ShipmentTrackingPositionWithheldReason = Literal["third_party_client"]

SHIPMENT_TRACKING_POSITION_WITHHELD_REASON_VALUES: set[
    ShipmentTrackingPositionWithheldReason
] = {
    "third_party_client",
}


def check_shipment_tracking_position_withheld_reason(
    value: str,
) -> ShipmentTrackingPositionWithheldReason:
    if value in SHIPMENT_TRACKING_POSITION_WITHHELD_REASON_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(ShipmentTrackingPositionWithheldReason, value)
