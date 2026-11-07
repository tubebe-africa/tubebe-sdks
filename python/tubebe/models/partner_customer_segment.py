# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerCustomerSegment = Literal[
    "banks_lenders",
    "distributors",
    "enterprises",
    "exporters",
    "freight_forwarders",
    "importers",
    "insurers",
    "manufacturers",
    "other",
    "producers",
    "public_sector",
    "retailers",
    "smes",
    "transporters",
    "warehouses",
    "wholesalers",
]

PARTNER_CUSTOMER_SEGMENT_VALUES: set[PartnerCustomerSegment] = {
    "banks_lenders",
    "distributors",
    "enterprises",
    "exporters",
    "freight_forwarders",
    "importers",
    "insurers",
    "manufacturers",
    "other",
    "producers",
    "public_sector",
    "retailers",
    "smes",
    "transporters",
    "warehouses",
    "wholesalers",
}


def check_partner_customer_segment(value: str) -> PartnerCustomerSegment:
    if value in PARTNER_CUSTOMER_SEGMENT_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerCustomerSegment, value)
