# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProposedOfferType = Literal[
    "hardware",
    "integration_connector",
    "other",
    "professional_service",
    "regulated_financial_service",
    "software",
]

PARTNER_PROPOSED_OFFER_TYPE_VALUES: set[PartnerProposedOfferType] = {
    "hardware",
    "integration_connector",
    "other",
    "professional_service",
    "regulated_financial_service",
    "software",
}


def check_partner_proposed_offer_type(value: str) -> PartnerProposedOfferType:
    if value in PARTNER_PROPOSED_OFFER_TYPE_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProposedOfferType, value)
