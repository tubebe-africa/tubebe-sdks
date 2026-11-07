# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from typing import Literal, cast

PartnerProposedOfferDeliveryModel = Literal[
    "field_service", "hybrid", "on_premise", "other", "remote_service", "saas"
]

PARTNER_PROPOSED_OFFER_DELIVERY_MODEL_VALUES: set[PartnerProposedOfferDeliveryModel] = {
    "field_service",
    "hybrid",
    "on_premise",
    "other",
    "remote_service",
    "saas",
}


def check_partner_proposed_offer_delivery_model(
    value: str,
) -> PartnerProposedOfferDeliveryModel:
    if value in PARTNER_PROPOSED_OFFER_DELIVERY_MODEL_VALUES:
        return value
    # Unknown values are kept: the API may add enum values (style guide, "Data types").
    return cast(PartnerProposedOfferDeliveryModel, value)
