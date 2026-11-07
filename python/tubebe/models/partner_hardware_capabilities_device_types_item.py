# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerHardwareCapabilitiesDeviceTypesItem = Literal[
    "gateways",
    "mobile_devices",
    "other",
    "printers",
    "rfid",
    "scanners",
    "sensors",
    "telematics",
]

PARTNER_HARDWARE_CAPABILITIES_DEVICE_TYPES_ITEM_VALUES: set[
    PartnerHardwareCapabilitiesDeviceTypesItem
] = {
    "gateways",
    "mobile_devices",
    "other",
    "printers",
    "rfid",
    "scanners",
    "sensors",
    "telematics",
}


def check_partner_hardware_capabilities_device_types_item(
    value: str,
) -> PartnerHardwareCapabilitiesDeviceTypesItem:
    if value in PARTNER_HARDWARE_CAPABILITIES_DEVICE_TYPES_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerHardwareCapabilitiesDeviceTypesItem, value)
