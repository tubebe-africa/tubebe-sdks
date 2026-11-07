# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerApplicationCreateTubebeObjectsItem = Literal[
    "compliance", "inventory", "invoices", "orders", "payments", "shipments"
]

PARTNER_APPLICATION_CREATE_TUBEBE_OBJECTS_ITEM_VALUES: set[
    PartnerApplicationCreateTubebeObjectsItem
] = {
    "compliance",
    "inventory",
    "invoices",
    "orders",
    "payments",
    "shipments",
}


def check_partner_application_create_tubebe_objects_item(
    value: str,
) -> PartnerApplicationCreateTubebeObjectsItem:
    if value in PARTNER_APPLICATION_CREATE_TUBEBE_OBJECTS_ITEM_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerApplicationCreateTubebeObjectsItem, value)
